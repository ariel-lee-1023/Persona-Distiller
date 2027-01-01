import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import cluster_budget as cb


class ClusterBudgetTests(unittest.TestCase):
    def cli(self, *args):
        return subprocess.run(
            [sys.executable, str(ROOT / 'scripts/cluster_budget.py'), *map(str, args)],
            capture_output=True, text=True,
        )

    def test_custom_calibration_can_exceed_former_ceiling(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'coefficients.json'
            path.write_text(json.dumps({'FIXED_FRAME': 7000}))
            with patch.object(cb, 'FIXED_FRAME', cb.FIXED_FRAME):
                cb.apply_coefficients(path)
                supply, budget, _, floored, recut, _ = cb.compute({}, 0, 100, 0)
        self.assertEqual(supply, 7080)
        self.assertEqual(budget, supply)
        self.assertFalse(floored)
        self.assertFalse(recut)

    def test_default_estimates_keep_floor_and_count_saturation(self):
        counts = {'apparatus': 12, 'moves': 12, 'applications': 8, 'fragments': 24}
        saturated = cb.compute(counts, 100, 100, 9, registers=3)
        overflow = cb.compute({key: value * 2 for key, value in counts.items()},
                              100, 100, 18, registers=6)
        self.assertEqual(saturated[:2], (5215, 5215))
        self.assertEqual(overflow[:2], saturated[:2])
        self.assertFalse(saturated[4])
        self.assertTrue(overflow[4])
        self.assertEqual(overflow[5], 3)
        supply, budget, _, floored, recut, _ = cb.compute({}, 0, 100, 0)
        self.assertEqual((supply, budget), (680, 1800))
        self.assertTrue(floored)
        self.assertFalse(recut)

    def test_router_estimate_uses_two_distinct_topics_even_when_the_largest_is_last(self):
        # With two siblings, the fixed terms total 710. Each move adds 90.
        spec = {"words_firsthand": 100, "clusters": [
            {"cluster_id": "A", "apparatus": 12, "moves": 4},
            {"cluster_id": "B"},
            {"cluster_id": "C", "apparatus": 12, "moves": 12},
        ]}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "topics.json"
            path.write_text(json.dumps(spec))
            result = self.cli(path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("C (2870) + A (2150) = 5020", result.stdout)
        self.assertIn("Formula-only", result.stdout)

    def test_router_needs_distinct_ids_but_allows_equal_costs(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "topics.json"
            for ids in (["A", "A"], ["A", ""], ["A", "B"]):
                with self.subTest(ids=ids):
                    path.write_text(json.dumps({"words_firsthand": 100, "clusters": [
                        {"cluster_id": name} for name in ids]}))
                    result = self.cli(path)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    if ids == ["A", "B"]:
                        self.assertIn("A (1800) + B (1800) = 3600", result.stdout)
                    else:
                        self.assertNotIn("= 3600", result.stdout)
                        self.assertIn("distinct cluster IDs", result.stdout)

    def test_legacy_ceiling_rejected_before_mutating_coefficients(self):
        before = cb.coefficient_set()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'coefficients.json'
            path.write_text(json.dumps({'FIXED_FRAME': 7000, 'CEILING': 6000}))
            with self.assertRaisesRegex(ValueError, 'CEILING.*removed'):
                cb.apply_coefficients(path)
        self.assertEqual(cb.coefficient_set(), before)

    def test_legacy_ceiling_cli_fails_without_writing_result(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'coefficients.json'
            output = Path(tmp) / 'budgets.json'
            path.write_text(json.dumps({'CEILING': 6000}))
            result = self.cli('--coefficients', path, '--single',
                              '--words-firsthand', 100, '--json', output)
            self.assertEqual(result.returncode, 2)
            self.assertIn('CEILING', result.stderr)
            self.assertIn('removed', result.stderr)
            self.assertFalse(output.exists())
            self.assertFalse(result.stdout)

    def test_cli_exports_uncapped_budget_in_existing_schema(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'coefficients.json'
            output = Path(tmp) / 'budgets.json'
            path.write_text(json.dumps({'FIXED_FRAME': 7000}))
            result = self.cli('--coefficients', path, '--single',
                              '--words-firsthand', 100, '--json', output)
            self.assertEqual(result.returncode, 0, result.stderr)
            rows = json.loads(output.read_text())
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['budget'], 7080)
        self.assertEqual(rows[0]['budget'], rows[0]['supply'])
        schema = json.loads((ROOT / 'references/schemas/scores.schema.json').read_text())
        Draft202012Validator(schema['properties']['cluster_budgets']).validate(rows)

    def test_emitted_coefficients_cannot_restore_ceiling(self):
        result = self.cli('--emit-coefficients')
        self.assertEqual(result.returncode, 0, result.stderr)
        coefficients = json.loads(result.stdout)
        self.assertNotIn('CEILING', coefficients)
        self.assertEqual(coefficients, cb.coefficient_set())


if __name__ == '__main__':
    unittest.main()
