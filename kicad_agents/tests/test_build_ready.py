from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from kicad_agents import build_ready


def test_limit_applies_to_both_plan_and_build(monkeypatch):
    items = list(range(5))
    monkeypatch.setattr('sys.argv', ['build_ready', '--run', '--limit', '3'])
    with patch.object(build_ready, 'selection', return_value=(items, {})), \
            patch.object(build_ready, 'plan') as plan, patch.object(build_ready, 'run') as run:
        build_ready.main()
    plan.assert_called_once_with(build_ready.ROOT, items[:3], {})
    run.assert_called_once_with(build_ready.ROOT, items[:3], False)


def test_invalid_limit_never_builds(monkeypatch):
    monkeypatch.setattr('sys.argv', ['build_ready', '--run', '--limit', '-1'])
    with pytest.raises(SystemExit) as error:
        build_ready.main()
    assert error.value.code == 2


def test_kicad_installation_precedence(tmp_path, monkeypatch):
    monkeypatch.delenv('KICAD_ROOT', raising=False)
    monkeypatch.setenv('ProgramFiles', str(tmp_path))
    base = tmp_path / 'KiCad'
    for version in ('11.0', '10.99'):
        cli = base / version / 'bin/kicad-cli.exe'
        cli.parent.mkdir(parents=True)
        cli.touch()
        assert build_ready.kicad_root() == base / version
    monkeypatch.setenv('KICAD_ROOT', str(tmp_path))
    assert build_ready.kicad_root() == tmp_path


def test_batch_continues_and_remembers_failures(tmp_path):
    items = [({'rank': f'N{i:03}', 'board': f'Board {i}'},
              {'id': f'electronic_breakout_test_{i}', 'sha256': f'hash{i}'})
             for i in range(1, 4)]
    calls = []

    def fake_run(cmd, **kwargs):
        calls.append(cmd)
        if 'action_documentation.py' in str(cmd[-1]):
            return SimpleNamespace(returncode=0)
        if cmd[-1] == '--check':
            return SimpleNamespace(returncode=1)
        return SimpleNamespace(returncode=1 if cmd[1].endswith('_2') else 0)

    with patch.object(build_ready, 'preflight'), \
            patch.object(build_ready, 'selection', return_value=(items, {})), \
            patch.object(build_ready.terra, 'digest', side_effect=lambda p: f'hash{p.name[-1]}'), \
            patch.object(build_ready.terra, 'definition', side_effect=lambda r, i: Path(i)), \
            patch.object(build_ready.terra, 'check_inputs'), \
            patch.object(build_ready.queue, 'source', return_value={}), \
            patch.object(build_ready, 'populated', return_value=True), \
            patch.object(build_ready.subprocess, 'run', side_effect=fake_run):
        assert build_ready.run(tmp_path, items) == 1
        state = build_ready.read_state(tmp_path)
        assert [state[x]['result'] for x in ('N001', 'N002', 'N003')] == ['built', 'failed', 'built']
        assert sum('action_documentation.py' in str(c[-1]) for c in calls) == 1
        calls.clear()
        assert build_ready.run(tmp_path, items) == 1
        assert not any(len(c) > 1 and c[1].endswith('_2') for c in calls)


def test_changed_definition_is_not_built(tmp_path):
    items = [({'rank': 'N001', 'board': 'Board'}, {'id': 'electronic_breakout_test', 'sha256': 'old'})]
    with patch.object(build_ready, 'preflight'), \
            patch.object(build_ready, 'selection', return_value=(items, {})), \
            patch.object(build_ready.terra, 'digest', return_value='changed'), \
            patch.object(build_ready.subprocess, 'run') as command:
        assert build_ready.run(tmp_path, items) == 1
        command.assert_not_called()
