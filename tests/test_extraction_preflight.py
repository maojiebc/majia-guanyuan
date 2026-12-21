"""Offline preflight checks use synthetic plans and never call BI."""
import fcntl
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import extraction_preflight as preflight


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.guard = self.root / 'guards'
        self.guard.mkdir()
        self.plan = {'schemaVersion': 1, 'profile': 'synthetic', 'datasetId': 'example',
                     'dateField': 'day', 'start': '2026-01-01', 'end': '2026-01-02',
                     'out': str(self.root / 'output'), 'minFreeBytes': 0}
        self.path = self.root / 'plan.json'
        self.path.write_text(json.dumps(self.plan))

    def tearDown(self):
        self.tmp.cleanup()

    def test_no_local_block_does_not_assert_remote_clear(self):
        result = preflight.inspect(self.path, self.guard)
        self.assertEqual(result['localStatus'], 'clear')
        self.assertEqual(result['serverStatus'], 'unknown')
        self.assertFalse((self.root / 'output').exists())

    def test_inflight_is_blocked_and_never_cleared(self):
        marker = self.guard / 'synthetic.json'
        marker.write_text(json.dumps({'inflight': {'id': 'x'}}))
        self.assertEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'blocked')
        self.assertTrue(json.loads(marker.read_text())['inflight'])

    def test_locked_profile_is_blocked(self):
        with (self.guard / 'synthetic.lock').open('w') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.assertEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'blocked')

    def test_corrupt_guard_is_unknown_not_clear(self):
        (self.guard / 'synthetic.json').write_text('{')
        self.assertEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'unknown')

    def test_empty_inflight_marker_is_unknown(self):
        marker = self.guard / 'synthetic.json'
        marker.write_text('{"inflight":{}}')
        self.assertEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'unknown')
        self.assertEqual(marker.read_text(), '{"inflight":{}}')

    def test_nonobject_plan_returns_structured_unknown(self):
        self.path.write_text('[]')
        result = subprocess.run([sys.executable, preflight.__file__, '--plan', str(self.path)],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(json.loads(result.stdout)['reasons'], ['invalid_plan'])

    def test_existing_incompatible_ledger_is_blocked(self):
        out = self.root / 'output'
        out.mkdir()
        (out / 'ledger.json').write_text(json.dumps({'planFingerprint': 'wrong', 'chunks': []}))
        self.assertEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'blocked')

    def test_malformed_ledger_is_unknown(self):
        from bounded_extract import load_plan
        from readonly_query import digest
        out = self.root / 'output'
        out.mkdir()
        (out / 'ledger.json').write_text(json.dumps({'planFingerprint': digest(load_plan(self.path)), 'chunks': []}))
        self.assertEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'unknown')

    def test_output_is_file_not_directory(self):
        (self.root / 'output').write_text('occupied')
        self.assertNotEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'clear')

    def test_nonobject_ledger_is_unknown(self):
        out = self.root / 'output'
        out.mkdir()
        (out / 'ledger.json').write_text('[]')
        self.assertEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'unknown')

    def test_unknown_chunk_status_is_unknown(self):
        from bounded_extract import load_plan
        from readonly_query import digest
        out = self.root / 'output'
        out.mkdir()
        (out / 'ledger.json').write_text(json.dumps({'planFingerprint': digest(load_plan(self.path)),
                                                     'status': 'ready', 'chunks': [{'status': 'invented'}]}))
        self.assertEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'unknown')

    def test_empty_ledger_chunks_is_unknown(self):
        from bounded_extract import load_plan
        from readonly_query import digest
        out = self.root / 'output'; out.mkdir()
        (out / 'ledger.json').write_text(json.dumps({'planFingerprint': digest(load_plan(self.path)),
                                                     'status': 'ready', 'chunks': []}))
        self.assertEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'unknown')

    def test_unwritable_output_is_blocked(self):
        out = self.root / 'output'; out.mkdir(); out.chmod(0o555)
        try:
            self.assertNotEqual(preflight.inspect(self.path, self.guard)['localStatus'], 'clear')
        finally:
            out.chmod(0o700)
