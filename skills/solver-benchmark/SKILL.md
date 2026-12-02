---
name: solver-benchmark
description: "Design, run, and verify numerical & physical benchmarks for physics simulation, neural fields, and neural PDE / numerical methods: Method of Manufactured Solutions (MMS) log-log convergence rates, conservation/invariant drift, element inversion & contact penetration checks, and fair Accuracy-vs-Wall-Clock Pareto frontiers (with neural training amortization break-even) against classical solvers. Use when user says \"验证求解器\", \"收敛阶测试\", \"物理守恒检查\", \"Pareto 对比\", \"solver benchmark\", \"convergence test\", \"MMS verification\", or needs SIGGRAPH/TOG/JCP-grade numerical validation."
argument-hint: "[solver-dir-or-results-json]"
allowed-tools: Bash(*), Read, Write, Edit, Grep, Glob, mcp__codex__codex, mcp__codex__codex-reply, mcp__manual_review__review, mcp__manual_review__review_reply, mcp__antigravity__antigravity, mcp__antigravity__antigravity-reply, mcp__grok__grok, mcp__grok__grok-reply, mcp__claude-review__review, mcp__claude-review__review_reply, mcp__claude-review__review_start, mcp__claude-review__review_reply_start, mcp__claude-review__review_status
---

# Solver Benchmark: Numerical Convergence, Physical Invariants & Pareto Verification

> **Before each reviewer slot**, follow [Selectable Reviewers](../shared-references/reviewer-backends.md):
> resolve invocation → `.aris/reviewer.json` → Claude Code default (Codex MCP)
> with `reviewer_route.py` through the canonical helper resolver, preserving this
> slot's tier, fresh contexts, source/image inputs and deterministic gates.
> Codex examples/pins below apply only to `backend=codex`; other routes use their
> own first-call/reply contract. Save the route and actual returned identity;
> unavailable selections are `REVIEW_UNAVAILABLE`. Classify acceptance from actual
> families/completion/scope. Forward invocation reviewer/model/effort overrides
> to reviewer-bearing children. Generation workers are unchanged.

Verify numerical convergence, physical invariants, and classical-vs-neural Pareto efficiency for: **$ARGUMENTS**

Read [`../shared-references/graphics-simulation-protocol.md`](../shared-references/graphics-simulation-protocol.md) and [`../shared-references/experiment-integrity.md`](../shared-references/experiment-integrity.md) first.

## Single-Owner Deterministic Helper (`solver_metrics.py`)

Resolve `SOLVER_METRICS` via Arch C (single-owner script shipped inside this skill):

```bash
SOLVER_METRICS="${CLAUDE_SKILL_DIR:-skills/solver-benchmark}/scripts/solver_metrics.py"
[ -f "$SOLVER_METRICS" ] || SOLVER_METRICS="skills/solver-benchmark/scripts/solver_metrics.py"
[ -f "$SOLVER_METRICS" ] || { [ -n "${ARIS_REPO:-}" ] && SOLVER_METRICS="$ARIS_REPO/skills/solver-benchmark/scripts/solver_metrics.py"; }
[ -f "$SOLVER_METRICS" ] || { echo "ERROR: solver_metrics.py not found" >&2; exit 1; }
```

Never eyeball convergence orders, energy drift percentages, or Pareto optimality in prose — compute them deterministically with `python3 "$SOLVER_METRICS"`.

## Five Mandatory Benchmark Axes

### Axis 1: Analytical / Manufactured-Solution Convergence (MMS)

1. Choose an analytical exact solution $u^\star(\mathbf{x}, t)$ (or plug a smooth non-polynomial manufactured ansatz into the PDE operator $\mathcal{N}[u^\star] = f$ to obtain exact forcing $f$ and boundary data $g$).
2. Evaluate spatial refinement $h \in \{h_0, h_0/2, h_0/4, h_0/8\}$ (or temporal refinement $\Delta t$) against $u^\star$ (never on a same-grid discrete proxy — no inverse crime!).
3. Compute relative $L_2$, $L_\infty$, and $H^1$ (gradient) errors, then run:
   ```bash
   python3 "$SOLVER_METRICS" convergence results/mms_refinement.json --expected-order 2.0
   ```
4. If `saturated_at_finest: true` is reported, diagnose whether the floor comes from `fp32` machine epsilon ($\sim 10^{-7}$), linear solver tolerance (`rtol`), Monte Carlo variance ($O(N^{-1/2})$), or neural spectral bias / fixed network capacity.

### Axis 2: Physical Invariants & Long-Horizon Stability

Instrument rollouts over both training horizon $[0, T_{\text{train}}]$ and **extrapolation horizon $[0, 5 T_{\text{train}}]$** to log per-step JSON records (`step`, `energy`, `momentum`, `divergence_l2`, `inverted_elements`, `max_penetration`):

```bash
python3 "$SOLVER_METRICS" invariants results/rollout_trace.json --mode conservative --max-energy-drift 0.02
# Use --mode dissipative for implicit backward Euler / IPC schemes where energy must not spuriously jump upward
```

Hard red flags:
- **Any element inversion** (`det(F) <= 0`, `total_inverted_elements > 0`) in elasticity/deformation claims claiming robustness
- **Contact tunneling / interpenetration** (`max_penetration > 0`) when claiming intersection-free simulation
- **Spurious energy injection** in dissipative/conservative integrators leading to late-horizon blow-up

### Axis 3: Fair Classical Baselines & Accuracy–Runtime Pareto Frontier

Compare against **strong, GPU-accelerated or C++/SIMD classical solvers** (e.g., Taichi / NVIDIA Warp PCG, cuSPARSE / AMGCL, CHOLMOD, PolyFEM, IPC Toolkit, JAX-CFD) across multiple resolution/tolerance operating points.

Ensure GPU timings synchronize properly (`torch.cuda.synchronize()` / `ti.sync()` / `wp.synchronize()`) after warm-up iterations, and record all offline + warmup + online costs:

```bash
python3 "$SOLVER_METRICS" pareto results/pareto_methods.json --reference "Classical-GPU-PCG-Fine"
```

Report:
- Which operating points lie on the **Pareto frontier** (`step_ms` vs. `error`)
- **Speedup at iso-accuracy** and **error reduction at iso-runtime**
- **Offline training + data generation + per-scene fit cost** and **`breakeven_steps`** ($N_{\text{break-even}}$) required to amortize neural overhead
- Peak GPU VRAM (GB) and total DoFs / vertices / particles / network parameters

### Axis 4: Stress Tests & Out-of-Distribution Generalization

Include at least two stress axes relevant to the claim:
- **Material stiffness / regime extremes**: Poisson's ratio $\nu \to 0.499$ (near-incompressibility locking), $10^4\times$ density/stiffness ratios, high Courant number $\mathrm{CFL} \gg 1$, or higher Reynolds number $\mathrm{Re}$.
- **Wild / complex geometry**: Thingi10K meshes with sliver elements, sharp creases, thin shells/strands, non-convex self-collision, or unseen CAD topologies.
- **Boundary condition / resolution zero-shot transfer**: evaluate Neural Operators or preconditioners at $2\times$–$4\times$ finer resolution than seen in training.

### Axis 5: Reviewer Audit of Benchmark Honesty

Send raw benchmark scripts, JSON outputs from `solver_metrics.py`, and summary tables to the external reviewer:

```
mcp__codex__codex:
  model: gpt-6-astra
  config: {"model_reasoning_effort": "xhigh"}
  sandbox: read-only
  cwd: [project directory]
  prompt: |
    Audit this simulation / neural-PDE solver benchmark for SIGGRAPH / ACM TOG / JCP rigor.
    Read directly:
    - Solver & baseline scripts: [list paths]
    - Raw result JSONs & solver_metrics.py outputs: [list paths]
    - Benchmark report: SOLVER_BENCHMARK_REPORT.md

    Verify:
    1. No inverse crime: how is ground truth computed vs evaluated discretizations?
    2. Baseline fairness: are classical baselines running on matched hardware/precision with idiomatic tolerances and synchronized GPU timing?
    3. Amortization honesty: are dataset generation, training, and per-scene warmup times reported alongside step_ms?
    4. Physical validity: do long-horizon rollouts preserve energy/momentum bounds, det(F) > 0, and non-penetration?
    5. Missing stress regime: what single test would a hostile SIGGRAPH or JCP reviewer demand?
```

## Output Artifact

Write `SOLVER_BENCHMARK_REPORT.md` + `SOLVER_BENCHMARK_SUMMARY.json` summarizing all 5 axes, the deterministic `solver_metrics.py` tables, and reviewer verdict. Save reviewer trace per [`../shared-references/review-tracing.md`](../shared-references/review-tracing.md).
