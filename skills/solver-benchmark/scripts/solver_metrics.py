#!/usr/bin/env python3
"""Deterministic numerical & physical verification metrics for graphics & PDE solvers.

Single-owner helper for `/solver-benchmark` (Arch C: lives inside
`skills/solver-benchmark/scripts/solver_metrics.py`, zero external dependencies).

Subcommands:
  convergence  Compute log-log OLS convergence order, pairwise orders, R^2, and
               saturation warnings from mesh/timestep refinement data.
  invariants   Audit rollout time-series for energy drift/blow-up, momentum drift,
               divergence error, element inversions (det(F) <= 0), and contact
               penetration.
  pareto       Compute accuracy-vs-runtime Pareto frontier, detect hardware/precision
               asymmetry, and calculate neural amortization break-even counts.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any


def compute_convergence(
    spacings: list[float],
    errors: list[float],
    expected_order: float | None = None,
    tolerance: float = 0.25,
) -> dict[str, Any]:
    """Compute empirical convergence order p in error ~ C * h^p via log-log OLS."""
    if len(spacings) != len(errors) or len(spacings) < 2:
        raise ValueError("Need matching spacings and errors lists of length >= 2.")
    pairs = sorted(zip(spacings, errors), key=lambda kv: kv[0], reverse=True)
    for h, err in pairs:
        if h <= 0 or not math.isfinite(h):
            raise ValueError(f"Invalid spacing value: {h}")
        if err < 0 or not math.isfinite(err):
            raise ValueError(f"Invalid error value: {err}")

    if any(err == 0 for _, err in pairs):
        return {
            "num_levels": len(pairs),
            "exact_machine_zero": True,
            "ols_order": float("inf"),
            "r_squared": 1.0,
            "pairwise_orders": [],
            "saturated_at_finest": False,
            "status": "PASS",
        }

    log_h = [math.log(h) for h, _ in pairs]
    log_e = [math.log(e) for _, e in pairs]
    n = len(pairs)
    mean_x = sum(log_h) / n
    mean_y = sum(log_e) / n
    sxx = sum((x - mean_x) ** 2 for x in log_h)
    if sxx <= 0:
        raise ValueError("Spacings must contain distinct values.")
    sxy = sum((x - mean_x) * (y - mean_y) for x, y in zip(log_h, log_e))
    syy = sum((y - mean_y) ** 2 for y in log_e)

    slope = sxy / sxx
    r_squared = (sxy * sxy) / (sxx * syy) if syy > 0 else 1.0

    pairwise: list[dict[str, float]] = []
    for (h_coarse, e_coarse), (h_fine, e_fine) in zip(pairs[:-1], pairs[1:]):
        dh = math.log(h_coarse / h_fine)
        p_local = math.log(e_coarse / e_fine) / dh if dh != 0 else 0.0
        pairwise.append(
            {
                "h_coarse": h_coarse,
                "h_fine": h_fine,
                "e_coarse": e_coarse,
                "e_fine": e_fine,
                "local_order": round(p_local, 4),
            }
        )

    # Detect saturation at finest resolution (common with fp32 floor or MLP spectral bias)
    saturated = False
    if len(pairwise) >= 2:
        coarse_order = pairwise[0]["local_order"]
        finest_order = pairwise[-1]["local_order"]
        if coarse_order >= 0.8 and finest_order < 0.35 * coarse_order:
            saturated = True

    status = "PASS"
    notes: list[str] = []
    if saturated:
        status = "WARN"
        notes.append(
            "Finest refinement level shows error saturation (check fp32 floor, solver tolerance, or neural spectral bias)."
        )
    if expected_order is not None and slope < expected_order - tolerance:
        status = "FAIL"
        notes.append(
            f"Observed order {slope:.3f} is below expected {expected_order:.3f} (tol={tolerance})."
        )

    return {
        "num_levels": n,
        "ols_order": round(slope, 4),
        "r_squared": round(r_squared, 5),
        "pairwise_orders": pairwise,
        "saturated_at_finest": saturated,
        "expected_order": expected_order,
        "status": status,
        "notes": notes,
    }


def audit_invariants(
    rollout: list[dict[str, Any]],
    mode: str = "conservative",
    max_energy_drift: float = 0.05,
    dissipation_slack: float = 1e-4,
) -> dict[str, Any]:
    """Audit a simulation rollout list of per-step dicts."""
    if not rollout:
        raise ValueError("Rollout list is empty.")

    blowup_step: int | None = None
    energies: list[float] = []
    max_div = 0.0
    total_inversions = 0
    max_penetration = 0.0
    max_mom_drift = 0.0
    p0: list[float] | None = None

    for idx, step in enumerate(rollout):
        step_id = int(step.get("step", idx))
        e_val = step.get("energy")
        if e_val is not None:
            e_f = float(e_val)
            if not math.isfinite(e_f):
                blowup_step = step_id
                break
            energies.append(e_f)
        div_val = step.get("divergence_l2", 0.0)
        if div_val is not None:
            div_f = float(div_val)
            if not math.isfinite(div_f):
                blowup_step = step_id
                break
            max_div = max(max_div, abs(div_f))
        inv_val = int(step.get("inverted_elements", 0) or 0)
        total_inversions += inv_val
        pen_val = float(step.get("max_penetration", 0.0) or 0.0)
        max_penetration = max(max_penetration, pen_val)

        mom = step.get("momentum")
        if isinstance(mom, list) and mom:
            vec = [float(v) for v in mom]
            if p0 is None:
                p0 = vec
            else:
                denom = max(math.sqrt(sum(v * v for v in p0)), 1e-12)
                diff = math.sqrt(sum((a - b) ** 2 for a, b in zip(vec, p0))) / denom
                max_mom_drift = max(max_mom_drift, diff)

    issues: list[str] = []
    status = "PASS"

    if blowup_step is not None:
        return {
            "num_steps_checked": len(rollout),
            "blowup_step": blowup_step,
            "status": "FAIL",
            "issues": [f"Non-finite (NaN/Inf) value encountered at step {blowup_step}."],
        }

    rel_energy_drift = 0.0
    non_monotone_jumps = 0
    if len(energies) >= 2:
        e0_scale = max(abs(energies[0]), 1e-12)
        rel_energy_drift = max(abs(e - energies[0]) / e0_scale for e in energies)
        for e_prev, e_next in zip(energies[:-1], energies[1:]):
            if e_next > e_prev + dissipation_slack * e0_scale:
                non_monotone_jumps += 1

        if mode == "conservative" and rel_energy_drift > max_energy_drift:
            status = "WARN" if rel_energy_drift < 5 * max_energy_drift else "FAIL"
            issues.append(
                f"Relative energy drift {rel_energy_drift:.4e} exceeds threshold {max_energy_drift:.4e}."
            )
        elif mode == "dissipative" and non_monotone_jumps > 0:
            status = "FAIL"
            issues.append(
                f"Spurious energy injection detected in {non_monotone_jumps} steps under dissipative mode."
            )

    if total_inversions > 0:
        status = "FAIL"
        issues.append(f"Detected {total_inversions} element inversions (det(F) <= 0).")

    if max_penetration > 0.0:
        if status == "PASS":
            status = "WARN"
        issues.append(f"Non-zero contact penetration observed: max={max_penetration:.4e}.")

    return {
        "num_steps_checked": len(rollout),
        "blowup_step": None,
        "mode": mode,
        "relative_energy_drift": round(rel_energy_drift, 6),
        "spurious_energy_jumps": non_monotone_jumps,
        "max_momentum_drift": round(max_mom_drift, 6),
        "max_divergence_l2": round(max_div, 6),
        "total_inverted_elements": total_inversions,
        "max_penetration": round(max_penetration, 6),
        "status": status,
        "issues": issues,
    }


def analyze_pareto(
    methods: list[dict[str, Any]],
    reference_name: str | None = None,
) -> dict[str, Any]:
    """Compute Pareto frontier over (step_ms, error) and amortization break-even."""
    if not methods:
        raise ValueError("Methods list is empty.")

    cleaned: list[dict[str, Any]] = []
    devices: set[str] = set()
    precisions: set[str] = set()

    for m in methods:
        name = str(m["name"])
        err = float(m["error"])
        step_ms = float(m["step_ms"])
        dev = str(m.get("device", "unspecified")).lower()
        prec = str(m.get("precision", "unspecified")).lower()
        devices.add(dev)
        precisions.add(prec)
        offline_sec = (
            float(m.get("train_hours", 0.0) or 0.0) * 3600.0
            + float(m.get("data_hours", 0.0) or 0.0) * 3600.0
            + float(m.get("fit_seconds", 0.0) or 0.0)
        )
        cleaned.append(
            {
                "name": name,
                "error": err,
                "step_ms": step_ms,
                "device": dev,
                "precision": prec,
                "offline_total_seconds": round(offline_sec, 2),
                "vram_gb": m.get("vram_gb"),
            }
        )

    pareto_names: list[str] = []
    for cand in cleaned:
        dominated = any(
            other["name"] != cand["name"]
            and other["step_ms"] <= cand["step_ms"]
            and other["error"] <= cand["error"]
            and (other["step_ms"] < cand["step_ms"] or other["error"] < cand["error"])
            for other in cleaned
        )
        cand["pareto_optimal"] = not dominated
        if not dominated:
            pareto_names.append(cand["name"])

    ref = None
    if reference_name:
        for c in cleaned:
            if c["name"] == reference_name:
                ref = c
                break

    if ref is not None:
        ref_step_s = ref["step_ms"] / 1000.0
        for c in cleaned:
            if c["name"] == ref["name"]:
                c["speedup_vs_ref"] = 1.0
                c["breakeven_steps"] = 0
                continue
            step_s = c["step_ms"] / 1000.0
            c["speedup_vs_ref"] = round(ref["step_ms"] / c["step_ms"], 3) if c["step_ms"] > 0 else None
            saved_per_step = ref_step_s - step_s
            if c["offline_total_seconds"] <= 0:
                c["breakeven_steps"] = 0
            elif saved_per_step > 0:
                c["breakeven_steps"] = math.ceil(c["offline_total_seconds"] / saved_per_step)
            else:
                c["breakeven_steps"] = None  # Slower per step AND has offline cost

    warnings: list[str] = []
    real_devices = {d for d in devices if d != "unspecified"}
    if len(real_devices) > 1:
        warnings.append(
            f"Mixed compute devices across compared methods ({sorted(real_devices)}): disclose CPU vs GPU hardware asymmetry explicitly."
        )
    real_precs = {p for p in precisions if p != "unspecified"}
    if len(real_precs) > 1:
        warnings.append(
            f"Mixed floating-point precisions ({sorted(real_precs)}): ensure error tolerance comparison accounts for fp32 vs fp64 floor."
        )

    return {
        "pareto_frontier": pareto_names,
        "methods": cleaned,
        "warnings": warnings,
    }


def _load_json(path_str: str) -> Any:
    text = sys.stdin.read() if path_str == "-" else Path(path_str).read_text(encoding="utf-8")
    return json.loads(text)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_conv = sub.add_parser("convergence", help="Compute log-log OLS convergence rate")
    p_conv.add_argument("input", help="JSON file (or '-') with {'spacings': [...], 'errors': [...]}")
    p_conv.add_argument("--expected-order", type=float, default=None)
    p_conv.add_argument("--tolerance", type=float, default=0.25)

    p_inv = sub.add_parser("invariants", help="Audit physical invariants across rollout steps")
    p_inv.add_argument("input", help="JSON file (or '-') containing list of step dicts or {'rollout': [...]}")
    p_inv.add_argument("--mode", choices=("conservative", "dissipative"), default="conservative")
    p_inv.add_argument("--max-energy-drift", type=float, default=0.05)

    p_par = sub.add_parser("pareto", help="Analyze accuracy-vs-runtime Pareto frontier & amortization")
    p_par.add_argument("input", help="JSON file (or '-') containing list of method dicts or {'methods': [...]}")
    p_par.add_argument("--reference", default=None, help="Classical baseline method name for speedup/break-even")

    args = parser.parse_args(argv)
    data = _load_json(args.input)

    if args.cmd == "convergence":
        res = compute_convergence(
            data["spacings"],
            data["errors"],
            expected_order=args.expected_order,
            tolerance=args.tolerance,
        )
    elif args.cmd == "invariants":
        steps = data["rollout"] if isinstance(data, dict) else data
        res = audit_invariants(steps, mode=args.mode, max_energy_drift=args.max_energy_drift)
    elif args.cmd == "pareto":
        methods = data["methods"] if isinstance(data, dict) else data
        res = analyze_pareto(methods, reference_name=args.reference)
    else:  # pragma: no cover
        return 2

    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
