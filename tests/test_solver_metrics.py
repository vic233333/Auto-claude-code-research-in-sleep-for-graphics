#!/usr/bin/env python3
"""Unit tests for skills/solver-benchmark/scripts/solver_metrics.py and tools/arxiv_fetch.py category filters."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SOLVER_METRICS_PATH = REPO_ROOT / "skills" / "solver-benchmark" / "scripts" / "solver_metrics.py"
CODEX_SOLVER_METRICS_PATH = (
    REPO_ROOT / "skills" / "skills-codex" / "solver-benchmark" / "scripts" / "solver_metrics.py"
)
ARXIV_FETCH_PATH = REPO_ROOT / "tools" / "arxiv_fetch.py"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class SolverMetricsTest(unittest.TestCase):
    def setUp(self):
        self.sm = _load("solver_metrics", SOLVER_METRICS_PATH)

    def test_mirror_script_is_byte_identical(self):
        self.assertEqual(
            SOLVER_METRICS_PATH.read_text(encoding="utf-8"),
            CODEX_SOLVER_METRICS_PATH.read_text(encoding="utf-8"),
        )

    def test_second_order_convergence_pass(self):
        spacings = [0.2, 0.1, 0.05, 0.025]
        errors = [0.04, 0.01, 0.0025, 0.000625]
        res = self.sm.compute_convergence(spacings, errors, expected_order=2.0)
        self.assertAlmostEqual(res["ols_order"], 2.0, places=3)
        self.assertEqual(res["status"], "PASS")
        self.assertFalse(res["saturated_at_finest"])

    def test_spectral_bias_or_fp32_saturation_detected(self):
        spacings = [0.2, 0.1, 0.05, 0.025]
        errors = [0.08, 0.02, 0.005, 0.0048]
        res = self.sm.compute_convergence(spacings, errors)
        self.assertTrue(res["saturated_at_finest"])
        self.assertEqual(res["status"], "WARN")

    def test_invariants_detects_element_inversion_and_energy_jump(self):
        rollout = [
            {"step": 0, "energy": 10.0, "momentum": [1.0, 0.0, 0.0], "inverted_elements": 0},
            {"step": 1, "energy": 9.8, "momentum": [1.0, 0.0, 0.0], "inverted_elements": 0},
            {"step": 2, "energy": 10.5, "momentum": [1.0, 0.0, 0.0], "inverted_elements": 2},
        ]
        res = self.sm.audit_invariants(rollout, mode="dissipative")
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(res["total_inverted_elements"], 2)
        self.assertGreaterEqual(res["spurious_energy_jumps"], 1)

    def test_pareto_and_amortization_breakeven(self):
        methods = [
            {"name": "GPU-PCG", "error": 1e-3, "step_ms": 100.0, "device": "gpu", "precision": "fp32"},
            {
                "name": "Neural-Precond-PCG",
                "error": 1e-3,
                "step_ms": 20.0,
                "train_hours": 1.0,
                "device": "gpu",
                "precision": "fp32",
            },
            {"name": "Dominated-Baseline", "error": 5e-2, "step_ms": 150.0, "train_hours": 2.0, "device": "gpu", "precision": "fp32"},
        ]
        res = self.sm.analyze_pareto(methods, reference_name="GPU-PCG")
        self.assertIn("Neural-Precond-PCG", res["pareto_frontier"])
        self.assertNotIn("Dominated-Baseline", res["pareto_frontier"])
        by_name = {m["name"]: m for m in res["methods"]}
        self.assertAlmostEqual(by_name["Neural-Precond-PCG"]["speedup_vs_ref"], 5.0)
        # 3600s / 0.08s saved per step = 45000 steps
        self.assertEqual(by_name["Neural-Precond-PCG"]["breakeven_steps"], 45000)

    def test_arxiv_category_filter_url_builder(self):
        af = _load("arxiv_fetch", ARXIV_FETCH_PATH)
        url = af._api_url("neural elasticity", max_results=5, start=0, categories="cs.GR,physics.comp-ph")
        self.assertIn("cat%3Acs.GR", url)
        self.assertIn("cat%3Aphysics.comp-ph", url)


if __name__ == "__main__":
    unittest.main()
