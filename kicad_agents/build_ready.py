"""Plan or build the current Terra-ready boards, one at a time.

The default is a read-only plan. --run builds only unchanged ready drafts;
it does not convert drafts to reviewed studies or touch other queue entries.
"""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import json
import os
import shutil
import subprocess
import sys

import yaml

from kicad_agents import next_250 as queue, terra_250 as terra
from kicad_agents.hobby_catalogue import populated
from kicad_agents.oomp_library import connector_assets
from kicad_agents.installation import kicad_root

ROOT = Path(__file__).resolve().parents[1]
RUN_DIR = Path('build/ready_studies')
STATE = RUN_DIR / 'state.json'
MIN_FREE = 1024 ** 3


def selection(root):
    rows = queue.targets(root)
    log = queue.read_log(root, rows)
    state = terra.read_state(root, log)
    outcomes = terra.outcomes(root, rows, log, state)
    return [(row, state[row['rank']]) for row in rows if outcomes[row['rank']] == 'ready'], outcomes


def preflight(root):
    cli = kicad_root() / 'bin/kicad-cli.exe'
    if not cli.is_file():
        raise ValueError(f'KiCad CLI not found: {cli}')
    if not shutil.which('inkscape'):
        raise ValueError('Inkscape not found on PATH')
    if shutil.disk_usage(root).free < MIN_FREE:
        raise ValueError('Less than 1 GiB free: stop and free disk space before building')
    connector_assets(root)


def read_state(root):
    path = root / STATE
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}


def save_state(root, state):
    path = root / STATE
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(state, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    tmp.replace(path)


def plan(root, items, outcomes):
    from collections import Counter
    print('Catalogue queue:', ', '.join(f'{k}={v}' for k, v in Counter(outcomes.values()).items()))
    print(f'{len(items)} ready drafts selected; none will be marked reviewed.')
    for row, entry in items:
        print(row['rank'], row['board'], entry['id'])


def run(root, items, retry_failures=False):
    preflight(root)
    state = read_state(root)
    run_dir = root / RUN_DIR
    run_dir.mkdir(parents=True, exist_ok=True)
    refresh_needed = False
    unresolved = []
    for row, entry in items:
        rank, identity, stamp = row['rank'], entry['id'], entry['sha256']
        previous = state.get(rank, {})
        if previous.get('sha256') == stamp and previous.get('result') == 'failed' and not retry_failures:
            print(f'{rank}: previous failure retained; use --retry-failures after investigation', flush=True)
            unresolved.append(rank)
            continue
        # Check the live queue and canonical definition immediately before each build.
        current, _ = selection(root)
        live = next((e for r, e in current if r['rank'] == rank), None)
        source = terra.definition(root, identity)
        if not live or live['id'] != identity or live['sha256'] != stamp or terra.digest(source) != stamp:
            print(f'{rank}: source or queue changed; skipping', flush=True)
            unresolved.append(rank)
            continue
        if shutil.disk_usage(root).free < MIN_FREE:
            print('Less than 1 GiB free: stopping the batch', flush=True)
            unresolved.append(rank)
            break
        log_file = run_dir / (rank + '.log')
        # A successful package check is authoritative for resume, not state alone.
        with log_file.open('a', encoding='utf-8') as log:
            log.write('\n=== ' + datetime.now(timezone.utc).isoformat(timespec='seconds') + ' ===\n')
            log.flush()
            try:
                data = queue.source(root, row, identity)
                terra.check_inputs(data, identity)
                if not populated(root, data):
                    raise ValueError('Populated metadata differs; investigate and rerun terra ready')
                cmd = [str(root / 'make.bat'), identity]
                checked = subprocess.run(cmd + ['--check'], cwd=root, stdout=log, stderr=subprocess.STDOUT)
                if checked.returncode == 0:
                    result = 'checked existing'
                    # A previous run may have stopped after publishing but before documentation.
                    refresh_needed = True
                else:
                    print(f'{rank}: building {identity}', flush=True)
                    built = subprocess.run(cmd, cwd=root, stdout=log, stderr=subprocess.STDOUT)
                    result = 'built' if built.returncode == 0 else 'failed'
                    refresh_needed = True
            except (ValueError, KeyError, TypeError, OSError, yaml.YAMLError) as exc:
                log.write(f'Pre-build check failed: {exc}\n')
                result = 'failed'
        state[rank] = {'id': identity, 'sha256': stamp, 'result': result,
                       'log': str(log_file.relative_to(root)),
                       'updated': datetime.now(timezone.utc).isoformat(timespec='seconds')}
        save_state(root, state)
        print(f'{rank}: {result} ({log_file.relative_to(root)})', flush=True)
        if result == 'failed':
            unresolved.append(rank)
    if refresh_needed:
        print('Refreshing catalogue, drawing gallery and READMEs', flush=True)
        subprocess.run([sys.executable, str(root / 'action_documentation.py')], cwd=root, check=True)
    print('Drafts remain unreviewed. Inspect generated outputs and logs before sign-off.')
    if unresolved:
        print('Unresolved:', ', '.join(unresolved))
        return 1
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='Build selected drafts one by one')
    parser.add_argument('--limit', type=int, help='Select only the first N ready drafts in queue order')
    parser.add_argument('--retry-failures', action='store_true', help='Retry previously failed builds')
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error('--limit must be positive')
    if args.retry_failures and not args.run:
        parser.error('--retry-failures requires --run')
    os.chdir(ROOT)
    items, outcomes = selection(ROOT)
    items = items[:args.limit]
    plan(ROOT, items, outcomes)
    if args.run:
        return run(ROOT, items, args.retry_failures)
    print('Plan only. Use --run to build these boards individually.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
