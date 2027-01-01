"""Fixed-profile recognition uses the files listed in each case."""
import json
from pathlib import Path
import tempfile
import unittest

import test_recognition as standard
import recognition_runner as rr
from completion_report import report
from workflow import Workflow, digest

FRAMEWORK = 'references/framework/index.md'
VOICE = 'references/voice/index.md'
INQUIRY = 'references/framework/inquiry.md'
STANCE = 'references/voice/stance.md'


class FixedRecognitionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / 'persona'
        self.ledger = self.root / 'transworld-identity'
        self.ledger.mkdir(parents=True)
        self.run = self.ledger / 'runs/test'
        (self.ledger / 'scope.md').write_text('Public hearing only.')
        (self.ledger / 'provenance.md').write_text('# Sources\n\nA fictional hearing.')
        (self.root / '.agents/skills').mkdir(parents=True)
        (self.root / '.agents/skills/examiner').symlink_to('../..')
        self.map = self.ledger / 'question-map.json'
        items = [dict(locator='turn 2', summary=summary, role='support', targets=[name + '#Claim'])
                 for name, summary in [(INQUIRY, 'Inspect before endorsing.'), (STANCE, 'Ask for correction.')]]
        self.map.write_text(json.dumps(dict(version=2, works=[
            dict(title='Hearing', scope='partial', read=['turn 2'], items=items)])))
        self.core = self.root / 'SKILL.md'
        self.core.write_text('---\nname: examiner\ndescription: Assess public reports.\n---\n'
                             '# Examiner\n\nEnglish by default.\n\n## Activation\n'
                             f'Read [reasoning]({FRAMEWORK}) and [expression]({VOICE}) in full.\n'
                             '<!-- question-map: 2 -->\n\n## Method\n'
                             f'I [check observations]({INQUIRY}) and [invite correction]({STANCE}).\n')
        for name, text in ((FRAMEWORK, '# Method\nI inspect [firsthand observations](inquiry.md).'),
                           (VOICE, '# Tone\nI [invite correction](stance.md) during disagreements.'),
                           (INQUIRY, '# Inquiry\n## Claim\nCheck raw observations. (Hearing · turn 2)'),
                           (STANCE, '# Stance\n## Claim\nInvite correction. (Hearing · turn 2)')):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        self.wf = Workflow.create(Path(tmp.name) / 'workflow.sqlite', self.root, 'Hearing', ['SKILL.md'])
        self.plan = standard.plan_fixture()
        for case, extra in zip(self.plan['cases'], ([INQUIRY], [], [STANCE])):
            case['references'] = [FRAMEWORK, VOICE, *extra]

    def freeze(self):
        return rr.freeze(self.root, self.plan, self.run, self.wf.path)

    def test_source_review_covers_each_runtime_file_including_both_indexes(self):
        unused = 'references/voice/texture.md'
        (self.root / unused).write_text('# Texture\n## Stress\nEnd on the disputed word. (Hearing · turn 2)')
        self.core.write_text(self.core.read_text() + f'In disputes I [choose my closing word]({unused}).\n')
        record = json.loads(self.map.read_text())
        record['works'][0]['items'].append(dict(locator='turn 2', summary='End on a key term.',
                                                role='support', targets=[unused + '#Stress']))
        self.map.write_text(json.dumps(record))
        frozen = self.freeze()
        for case in frozen['loaded_inputs'].values():
            self.assertNotIn(unused, case['persona'])
        deps = {p: digest(t) for p, t in rr.runtime_snapshot(self.root).items()}
        review = self.root.parent / 'review.json'
        for missing in ('SKILL.md', FRAMEWORK, VOICE, INQUIRY, STANCE, unused, None):
            with self.subTest(missing=missing):
                checks = [dict(claim='Inspect before endorsing.', outcome='passed', assessment='Supported.',
                               condition_or_exception='Unless independently verified.', evidence_ids=['E1'],
                               dependencies={p: h}) for p, h in deps.items() if p != missing]
                review.write_text(json.dumps(dict(summary='Compared against the hearing.', reviewer='Editor',
                                                  reviewed_all_core_claims=True, limitations=[], source_checks=checks)))
                result = report(self.root, self.wf, review)
                self.assertEqual(result['gates']['package'], 'passed')
                self.assertEqual(result['gates']['source'], 'inconclusive' if missing else 'passed')
                self.assertEqual(result['delivery_status'], 'candidate' if missing else 'standard_accepted')
                self.assertEqual(result['gates']['machine_recognition'], 'not_run')

    def test_removed_marker_cannot_make_a_partial_review_sufficient(self):
        self.freeze()
        self.core.write_text(self.core.read_text().replace('<!-- question-map: 2 -->', ''))
        checks = [dict(claim='Inspect before endorsing.', outcome='passed', assessment='Supported.',
                       condition_or_exception='Unless independently verified.', evidence_ids=['E1'],
                       dependencies={'SKILL.md': digest(self.core.read_text())})]
        review = self.root.parent / 'review.json'
        review.write_text(json.dumps(dict(summary='Checked.', reviewer='Editor', reviewed_all_core_claims=True,
                                          limitations=[], source_checks=checks)))
        result = report(self.root, self.wf, review)
        self.assertEqual(result['gates']['package'], 'failed')
        self.assertEqual(result['gates']['source'], 'inconclusive')

    def test_example_freezes_and_selects_only_the_named_depths(self):
        example = Path(__file__).resolve().parents[1] / 'assets/standard-plan.example.json'
        deadline = self.plan['generation']['deadline']
        self.plan = json.loads(example.read_text())
        self.plan['generation']['deadline'] = deadline
        frozen = self.freeze()
        self.assertEqual(set(self.plan['affected_modules']), {'SKILL.md', FRAMEWORK, VOICE, INQUIRY, STANCE})
        for case, included, excluded in zip(frozen['plan']['cases'], [INQUIRY, INQUIRY, STANCE], [STANCE, STANCE, INQUIRY]):
            with self.subTest(case=case['id']):
                request = rr.request_for(frozen, case, 'persona')
                self.assertEqual(set(request['dependencies']), {'SKILL.md', FRAMEWORK, VOICE, included})
                self.assertEqual(request['dependencies'], frozen['loaded_inputs'][case['id']]['persona'])
                text = request['messages'][0]['content']
                self.assertIn((self.root / included).read_text(), text)
                self.assertNotIn((self.root / excluded).read_text(), text)
                control = rr.request_for(frozen, case, 'control')
                self.assertEqual(control['dependencies'], {})
                self.assertNotIn('Runtime perspective:', control['messages'][0]['content'])

    def test_each_case_explicitly_includes_both_indexes(self):
        for missing in (FRAMEWORK, VOICE):
            with self.subTest(missing=missing):
                self.plan['cases'][1]['references'] = [p for p in (FRAMEWORK, VOICE) if p != missing]
                with self.assertRaisesRegex(ValueError, 'index'):
                    self.freeze()
        self.assertFalse(self.run.exists())
        self.assertEqual(self.wf.status()['consumed'], 0)

    def test_suite_samples_each_populated_side(self):
        for index in (0, 2):
            with self.subTest(case=index):
                case = self.plan['cases'][index]
                original = case['references']
                case['references'] = [FRAMEWORK, VOICE]
                with self.assertRaises(ValueError):
                    self.freeze()
                case['references'] = original
        self.assertFalse(self.run.exists())

    def test_missing_map_rejected_before_creating_an_assessment(self):
        self.map.unlink()
        with self.assertRaisesRegex(ValueError, 'question-map'):
            self.freeze()
        self.assertFalse(self.run.exists())

    def test_optional_routes_can_only_name_the_matching_indexes(self):
        for routes in ({'voice': STANCE}, {'frameworks': VOICE}, {'alternate': FRAMEWORK}, ['voice']):
            with self.subTest(routes=routes):
                self.plan['runtime_routes'] = routes
                with self.assertRaisesRegex(ValueError, 'runtime_routes'):
                    self.freeze()
        self.plan['runtime_routes'] = {'frameworks': FRAMEWORK, 'voice': VOICE}
        frozen = self.freeze()
        self.assertEqual(set(frozen['loaded_inputs']['1']['persona']), {'SKILL.md', FRAMEWORK, VOICE})

    def test_missing_marker_cannot_downgrade_a_fixed_package(self):
        self.core.write_text(self.core.read_text().replace('<!-- question-map: 2 -->', ''))
        with self.assertRaisesRegex(ValueError, 'question-map'):
            self.freeze()
        self.assertFalse(self.run.exists())

    def test_prior_run_replays_exactly_but_a_map_only_upgrade_cannot_freeze(self):
        old = standard.RunnerTests()
        old.setUp()
        self.addCleanup(old.doCleanups)
        core = old.root / 'SKILL.md'
        core.write_text(core.read_text().replace('# Method\n', '# Method\n<!-- question-map: 1 -->\n')
                        .replace('Use references/topic.md', 'Use [the test](references/topic.md)'))
        (old.root / 'references/topic.md').write_text('# Report\nCheck the observations. (Hearing · turn 2)')
        record = old.root / 'transworld-identity/question-map.json'
        item = dict(locator='turn 2', summary='Inspect first.', role='support', targets=['references/topic.md#Report'])
        record.write_text(json.dumps(dict(version=1, works=[
            dict(title='Hearing', scope='partial', read=['turn 2'], items=[item])])))
        self.assertEqual(standard.validate_package(old.root)['verdict'], 'PASS')
        old.run = old.run.with_name('version-one')
        before = rr.freeze(old.root, old.plan, old.run, old.wf.path)
        result = old.execute()
        self.assertEqual(result['recognition']['outcome'], 'passed')
        self.assertEqual(set(before['loaded_inputs']['0']['persona']), {'SKILL.md', 'references/topic.md'})
        record.write_text(self.map.read_text())
        replay = old.execute(allow_dispatch=False)
        self.assertEqual(replay['records'], result['records'])
        self.assertEqual(replay['recognition'], result['recognition'])
        with self.assertRaisesRegex(ValueError, 'question-map'):
            rr.freeze(old.root, old.plan, old.run.with_name('partial'), old.wf.path)

    def test_preflight_rejects_unmapped_material_before_freeze(self):
        doc = json.loads(self.map.read_text())
        doc['works'][0]['items'].pop()
        self.map.write_text(json.dumps(doc))
        with self.assertRaisesRegex(ValueError, 'retained record'):
            self.freeze()
        self.assertFalse(self.run.exists())
        self.assertEqual(self.wf.status()['consumed'], 0)
