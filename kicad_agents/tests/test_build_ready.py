from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from kicad_agents import build_ready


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
