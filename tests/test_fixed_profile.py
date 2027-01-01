"""Exercise the public package checker on two functions of the same passage."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
V = 'references/voice/index.md'
F = 'references/framework/index.md'
INQUIRY = 'references/framework/inquiry.md'
ARC = 'references/voice/architecture.md'


class FixedPackage(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / 'persona'
        self.private = self.root / 'transworld-identity'
        self.private.mkdir(parents=True)
        (self.private / 'provenance.md').write_text('# Record\n\nA fictional essay and a repetition.')
        (self.private / 'scope.md').write_text('A fragment of one critical essay and an addendum.')
        (self.root / '.agents/skills').mkdir(parents=True)
        (self.root / '.agents/skills/examiner').symlink_to('../..')
        (self.private / 'episodic.md').write_text('# Why this file is small\n\nOne episode under review.')
        self.core = self.root / 'SKILL.md'
        self.core.write_text('---\nname: examiner\ndescription: Examine claims of priority.\n---\n'
                             '# Examiner\n\nEnglish by default.\n\n## Activation\n'
                             'Read [reasoning](' + F + ') and [expression](' + V + ') in full.\n'
                             '<!-- question-map: 2 -->\n\n## Priority\n'
                             'I check the [date of the precedent](' + INQUIRY + '). '
                             'When reporting the comparison, [return to the claim](' + ARC + ').\n')
        self.write(F, '# Reasoning\nSeparate first use from independent recurrence. [Investigate](inquiry.md)')
        self.write(V, '# Expression\nFor readers of the essay, return to the original image. [Sequence](architecture.md)')
        self.write(INQUIRY, '# Inquiry\n## Dates\nOnly an earlier instance can disprove priority. (Essay · §3)')
        self.write(ARC, '# Composition\n## Return\nThe closing image turns the inventor’s term back on her. (Essay · §3)')
        self.record = self.private / 'question-map.json'
        self.items = [
            dict(locator='§3', summary='Distinguish a precedent from a parallel.', role='support',
                 targets=[INQUIRY + '#Dates']),
            dict(locator='§3', summary='Reuse the speaker’s term with a new referent.', role='support',
                 targets=[ARC + '#Return'])]
        self.doc = dict(version=2, works=[
            dict(title='Essay', scope='partial', read=['§3'], items=self.items),
            dict(title='Addendum', scope='full', read=['p. 1'], items=[
                dict(locator='p. 1', summary='Same incident.', role='support', reason='Adds no distinction.')])])

    def write(self, rel, value):
        path = self.root / rel
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(value + '\n')

    def run_check(self, *args, passes=True, save=True):
        if save:
            self.record.write_text(json.dumps(self.doc))
        out = self.root.parent / 'report.json'
        out.unlink(missing_ok=True)
        cmd = [sys.executable, str(ROOT / 'scripts/validate_package.py'), str(self.root), '--json', str(out), *args]
        result = subprocess.run(cmd, capture_output=True, text=True)
        self.assertTrue(out.is_file(), result.stderr)
        self.assertEqual(result.returncode, 0 if passes else 1, result.stdout + result.stderr)
        return json.loads(out.read_text())

    def test_one_span_contributes_to_both_sides_from_either_install_layout(self):
        for layout in ('root', 'discovery'):
            data = self.run_check('--require-fixed-labels', '--strict', '--layout', layout)
            coverage = data['question_map']
            self.assertEqual((coverage['mode'], coverage['inspected'], coverage['contributing'],
                              coverage['modules']), ('fixed', 2, 1, 2))
            self.assertGreater(data['load_estimates']['standing_tokens_est'], 0)

    def test_load_estimates_follow_case_lists_and_reject_incomplete_suites(self):
        plan = self.root.parent / 'plan.json'
        cases = [dict(id='minimal', references=[F, V]),
                 dict(id='contrast', references=[V, F, INQUIRY, ARC]),
                 dict(id='third', references=[F, V])]
        plan.write_text(json.dumps(dict(cases=cases)))
        load = self.run_check('--plan', str(plan))['load_estimates']
        self.assertEqual(load['case_tokens_est']['minimal'], load['standing_tokens_est'])
        self.assertGreater(load['case_tokens_est']['contrast'], load['standing_tokens_est'])
        for invalid in (dict(cases=cases[:2]), dict(cases=cases, runtime_routes={'voice': ARC})):
            plan.write_text(json.dumps(invalid))
            self.run_check('--plan', str(plan), passes=False)
        for refs in ([V, INQUIRY, ARC], [V, F, ARC], [V, F, INQUIRY], [V, F, ARC, INQUIRY, 'other.md']):
            cases[1]['references'] = refs
            plan.write_text(json.dumps(dict(cases=cases)))
            self.run_check('--plan', str(plan), passes=False)

    def test_a_retained_item_has_one_home_even_when_two_citations_would_resolve(self):
        self.items[0]['targets'].append(ARC + '#Return')
        self.run_check(passes=False)
        self.items[0]['targets'].pop()
        self.items.append(dict(self.items[0], targets=[ARC + '#Return']))
        self.run_check(passes=False)

    def test_closed_tree_direct_links_and_atomic_version(self):
        self.run_check('--require-question-map')
        for forbidden in ('voice.md', 'frameworks.md', 'clusters/question.md', 'framework/essay.md',
                          'voice/misc.md', 'voice/stance/sub.md', 'voice/style.txt'):
            extra = self.root / 'references' / forbidden
            extra.parent.mkdir(exist_ok=True, parents=True)
            extra.write_text('# Extra\n')
            self.run_check(passes=False)
            extra.unlink()
            if extra.parent.name in ('clusters', 'stance'):
                extra.parent.rmdir()
        original = self.core.read_text()
        for changed in (original.replace('<!-- question-map: 2 -->', ''),
                        original.replace('map: 2', 'map: 1'),
                        original.replace('[expression](' + V + ')', 'expression'),
                        original.replace('(' + ARC + ')', '(references/voice/index.md)')):
            self.core.write_text(changed)
            self.run_check(passes=False)
        self.core.write_text(original)
        self.doc['version'] = 1
        self.run_check(passes=False)
        self.record.unlink()
        self.run_check(passes=False, save=False)

    def test_empty_side_needs_an_honest_index_and_no_padding(self):
        (self.root / ARC).unlink()
        self.core.write_text(self.core.read_text().replace('[return to the claim](' + ARC + ')', 'read the account'))
        self.items[1] = dict(locator='§3', role='support', summary='Closure not observed.',
                             reason='The surviving text ends mid-sentence.')
        self.write(V, '# Voice\nOnly an edited fragment survives. The ending is unknown.')
        self.assertEqual(self.run_check()['question_map']['modules'], 1)
        self.write(V, '# Voice\n<!-- assumed style -->')
        self.run_check(passes=False)
        self.write(V, '# Voice\nEdited fragment only.')
        self.write(ARC, '# Composition\n## Return\n[Framing] No evidence yet.')
        self.run_check(passes=False)

    def test_quoted_speaker_needs_a_local_cue_and_cannot_become_standing_assent(self):
        self.items.append(dict(locator='§3', role='other speaker', cue='inventor',
                               summary='I invented this.', targets=[INQUIRY + '#Dates']))
        path = self.root / INQUIRY
        original = path.read_text()
        self.run_check(passes=False)
        path.write_text(original + '\nThe inventor claims priority. (Essay · §3 · inventor)\n')
        self.run_check()
        path.write_text(original)
        self.items[-1]['targets'] = [F + '#Reasoning']
        self.run_check(passes=False)
        with (self.root / F).open('a') as out:
            out.write('\nThe inventor claims priority. (Essay · §3 · inventor)\n')
        self.run_check()
        with (self.root / F).open('a') as out:
            out.write('\nExtra claim. (Addendum · p. 1)\n')
        self.run_check(passes=False)

    def test_zero_contribution_and_standing_only_with_no_optional_depth(self):
        for name in (ARC, INQUIRY):
            (self.root / name).unlink()
        self.core.write_text(self.core.read_text().split('## Priority')[0] + '## Priority\nI check dates.\n')
        self.write(F, '# Reasoning\nCheck dates.')
        self.write(V, '# Expression\nNo reliable record of delivery survives.')
        self.items[:] = [dict(locator='§3', summary='Date check', role='support', targets=[F + '#Reasoning'])]
        counts = self.run_check()['question_map']
        self.assertEqual((counts['contributing'], counts['modules']), (1, 0))
        self.items[0]['locator'] = '§4'
        self.run_check(passes=False)

    def test_no_alternate_root_monolith_or_clusters(self):
        for name in ('voice.md', 'frameworks.md', 'clusters'):
            path = self.root / name
            if name.endswith('.md'):
                path.write_text('# Duplicate')
            else:
                path.mkdir()
            self.run_check(passes=False)
            if path.is_file():
                path.unlink()
            else:
                path.rmdir()

    def test_all_seven_files_are_usable_and_large_inputs_are_advisory(self):
        for name in ('framework/lenses', 'framework/mechanisms', 'framework/decisions',
                     'voice/stance', 'voice/texture'):
            target = 'references/' + name + '.md'
            self.write(target, '# Example\nAn observation about ' + name + '. (Essay · §3)')
            self.items.append(dict(locator='§3', summary=name, role='support', targets=[target + '#Example']))
            with self.core.open('a') as stream:
                stream.write(f'Use [{name}]({target}).\n')
        with (self.root / ARC).open('a') as stream:
            stream.write('\n' + 'Long example. ' * 4000 + '(Essay · §3)\n')
        output = self.run_check('--strict', '--require-fixed-labels')
        self.assertEqual(output['question_map']['modules'], 7)
        self.assertIn(ARC, json.dumps(output['size_advisories']))

    def test_documented_example_matches_the_live_validator(self):
        doc = (ROOT / 'references/question-map.md').read_text()
        self.doc = json.loads(doc.split('```json\n')[1].split('```')[0])
        for name, block in zip((INQUIRY, ARC), doc.split('```markdown\n')[1:]):
            self.write(name, block.split('```')[0])
        data = self.run_check('--require-fixed-labels')['question_map']
        self.assertEqual((data['inspected'], data['contributing'], data['modules']), (2, 1, 2))

    def test_literal_source_codes_are_not_legacy_cluster_links(self):
        self.doc['works'][0]['read'] = ['C12']
        for item in self.items:
            item['locator'] = 'C12'
        for name in (ARC, INQUIRY):
            path = self.root / name
            path.write_text(path.read_text().replace('§3', 'C12'))
        self.run_check('--require-fixed-labels')

    def test_old_custom_subdirectories_alone_do_not_select_the_new_profile(self):
        for fd in (F, V, INQUIRY, ARC):
            (self.root / fd).unlink()
        self.write('references/voice.md', '# Overview\nA recurring question.')
        self.write('references/frameworks.md', '# Perspective\nCheck precedence.')
        self.write('references/voice/essays.md', '# Essays\nReview one closing image.')
        self.core.write_text(self.core.read_text().split('## Activation')[0] +
                             '## Activation\nSee [essays](references/voice/essays.md).\n')
        self.assertEqual(self.run_check(save=False)['question_map']['mode'], 'legacy')
        self.run_check('--require-fixed-labels', save=False, passes=False)
