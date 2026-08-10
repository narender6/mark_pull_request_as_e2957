import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
import mark_pull_request_as_e2957 as mod

def test_cli_runs():
    assert mod.cli([]) in (0, 1)
