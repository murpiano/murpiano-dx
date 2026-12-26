"""Deployment retention must keep the verified current deployment."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DeploymentCleanup(unittest.TestCase):
    def run_cleanup(self, state):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            log = base / 'calls'
            gh = base / 'gh'
            gh.write_text(r"""#!/usr/bin/env python3
import json, os, sys
args = sys.argv[1:]
with open(os.environ['CALL_LOG'], 'a') as output:
    output.write(json.dumps(args) + '\n')
if '--slurp' in args:
    print(json.dumps([[{'id': 1, 'sha': 'old'}, {'id': 2, 'sha': 'current'}]]))
elif args[1].endswith('/statuses') and '-X' not in args:
    print(os.environ['CURRENT_STATE'])
""")
            gh.chmod(0o755)
            env = dict(os.environ, PATH=str(base) + os.pathsep + os.environ['PATH'],
                       GITHUB_REPOSITORY='owner/repo', GITHUB_SHA='current',
                       CALL_LOG=str(log), CURRENT_STATE=state)
            result = subprocess.run(['bash', str(ROOT / '.github/scripts/cleanup-deployments.sh')],
                                    env=env, text=True, capture_output=True)
            return result, log.read_text()

    def test_keeps_current_and_deletes_old_after_success(self):
        result, calls = self.run_cleanup('success')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('"repos/owner/repo/deployments/1", "-X", "DELETE"', calls)
        self.assertNotIn('"repos/owner/repo/deployments/2", "-X", "DELETE"', calls)

    def test_failed_current_deployment_does_not_remove_anything(self):
        result, calls = self.run_cleanup('failure')
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn('"DELETE"', calls)
        self.assertNotIn('"POST"', calls)
