"""Public offline delivery path. Only local files, no recognition fixtures."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

from jsonschema import Draft202012Validator, ValidationError

import test_fixed_profile as samples

SCRIPT = samples.ROOT / 'scripts/completion_report.py'
NOTE = 'Essay §3 supports the correction and its delayed ending. Only the printed fragment was available.'


class SourceDelivery(unittest.TestCase):
    def setUp(self):
        self.case = case = samples.FixedPackage()
        case.setUp()
        self.addCleanup(case.doCleanups)
        case.record.write_text(json.dumps(case.doc))
        self.out = case.private / 'validation.json'

    def record(self, *args):
        proc = subprocess.run([sys.executable, '-B', str(SCRIPT), str(self.case.root),
                               '--require-fixed-labels', *map(str, args), '--out', str(self.out)],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(self.out.read_text())

    def test_ordinary_edition_needs_only_existing_records_and_one_conclusion(self):
        before = set(self.case.private.iterdir())
        result = self.record('--source-note', NOTE)
        self.assertEqual(result['delivery_status'], 'standard_accepted')
        self.assertEqual(result['delivery_basis'], 'source_grounded')
        self.assertEqual(result['gates'], dict(package='passed', source='passed', machine_recognition='not_run'))
        self.assertEqual(result['source_review']['summary'], NOTE)
        self.assertEqual(result['budget'], {})
        schema = samples.ROOT / 'references/schemas/validation.schema.json'
        validator = Draft202012Validator(json.loads(schema.read_text()))
        validator.validate(result)
        result['gates']['machine_recognition'] = 'passed'
        with self.assertRaises(ValidationError):
            validator.validate(result)
        self.assertIsNone(result['run_id'])
        self.assertEqual(set(self.case.private.iterdir()) - before, {self.out})
        self.assertEqual(list(self.case.root.parent.rglob('*.sqlite')), [])

    def test_missing_stale_and_defective_record_cannot_pass_as_current(self):
        self.assertEqual(self.record()['gates']['source'], 'inconclusive')
        self.record('--source-note', NOTE)
        self.assertEqual(self.record('--review', self.out)['delivery_status'], 'standard_accepted')
        arc = self.case.root / samples.ARC
        arc.write_text(arc.read_text() + '\nLater change.\n')
        self.assertEqual(self.record('--review', self.out)['delivery_status'], 'candidate')
        defective = self.record('--source-defect', 'Unresolved attribution error.')
        self.assertEqual(defective['gates']['machine_recognition'], 'not_run')
        self.assertEqual(defective['gates']['source'], 'failed')
        self.assertEqual(self.record('--review', self.out)['gates']['source'], 'failed')

    def test_old_bytes_and_runs_survive_without_resuming(self):
        old = b'{"delivery_status": "candidate","recognition":{"outcome":"inconclusive"}}\r\n'
        self.out.write_bytes(old)
        frozen = self.case.private / 'runs/memo/frozen.json'
        frozen.parent.mkdir(parents=True)
        frozen.write_bytes(b'prior run stays opaque')
        result = self.record('--source-note', NOTE)
        self.assertEqual(result['source_grounded_status'], 'standard_accepted')
        self.assertEqual(result['recognition']['outcome'], 'not_run')
        self.assertEqual(frozen.read_bytes(), b'prior run stays opaque')
        self.assertEqual([p.read_bytes() for p in (self.case.private / 'history').iterdir()], [old])

    def test_single_insight_no_forced_voice_depth_or_other_ledgers(self):
        (self.case.private / 'episodic.md').unlink()
        (self.case.root / samples.ARC).unlink()
        self.case.write(samples.V, '# Voice\nThe excerpt supports the argument only. The editor supplied the wording.')
        self.case.core.write_text(self.case.core.read_text().split('When reporting')[0])
        self.case.items.pop()
        self.case.run_check('--strict', '--require-fixed-labels')
        self.assertEqual(self.record('--source-note', 'Edited Essay §3 gives the priority distinction only.')[
            'delivery_status'], 'standard_accepted')

    def test_finder_file_is_inert_and_cannot_become_a_route(self):
        self.record('--source-note', NOTE)
        path = self.case.root / 'references/voice/.DS_Store'
        path.write_bytes(b'\x00\xff')
        self.assertEqual(self.record('--review', self.out)['delivery_status'], 'standard_accepted')
        voice = self.case.root / samples.V
        original = voice.read_text()
        voice.write_text(original + '\n[hidden](.DS_Store)\n')
        self.case.run_check(passes=False)
        voice.write_text(original)
        path.unlink()
        path.symlink_to('index.md')
        self.case.run_check(passes=False)
        path.unlink()
        path.mkdir()
        self.case.run_check(passes=False)
        path.rmdir()
        path.with_name('.other').write_text('Other')
        self.case.run_check(passes=False)

    def test_stale_ledger_and_edited_note_lose_support(self):
        saved = self.record('--source-note', NOTE)
        saved['source_review']['summary'] = 'Unrelated to original work.'
        self.out.write_text(json.dumps(saved))
        self.assertEqual(self.record('--review', self.out)['gates']['source'], 'inconclusive')
        self.record('--source-note', NOTE)
        self.case.record.write_text(json.dumps(self.case.doc, indent=2))
        self.assertEqual(self.record('--review', self.out)['gates']['source'], 'inconclusive')

    def test_read_only_preview_rejects_missing_support_without_rewriting_report(self):
        self.record('--source-note', NOTE)
        saved = self.out.read_bytes()
        result = subprocess.run([sys.executable, '-B', str(SCRIPT), str(self.case.root)],
                                capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout)['delivery_status'], 'candidate')
        self.assertEqual(self.out.read_bytes(), saved)
