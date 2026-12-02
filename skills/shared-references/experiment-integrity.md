# Experiment Integrity Protocol

## Core Principle

**The model that writes experiment code must NOT be the model that judges experiment integrity.** This is the same principle as reviewer-independence, applied to experiments, numerical simulations, and visual evaluations.

## Prohibited Patterns

### 1. Fake Ground Truth & Inverse Crime
- ❌ Creating synthetic "reference" from model outputs and comparing against it
- ❌ Using baseline neural model outputs as ground truth
- ❌ **Inverse crime**: solving a reference PDE / simulation on the exact same coarse mesh, timestep, or basis space used by the evaluated method and calling that discretization error zero
- ✅ Using analytical / Method of Manufactured Solutions (MMS) exact solutions, real physical measurements, or high-resolution ($4\times$+ finer spatial/temporal) independent reference solvers
- ✅ Using official evaluation scripts when available
- ✅ Proxy evaluation is allowed IF explicitly labeled as `synthetic_proxy`

### 2. Score Normalization & Error Metric Fraud
- ❌ Dividing metrics by max/min of model's own output to get 0.99+
- ❌ Rescaling error fields per-method with independent colorbars to hide large baseline vs. method discrepancies
- ❌ Reporting unnormalized point-sampled PDE residual loss on training collocation points as "solution error" (residual $\neq$ solution error $\|u - u^\star\|_{L^2}$!)
- ✅ Reporting relative $L_2$ / $H^1$ / $L_\infty$ solution error $\|u - u^\star\| / \|u^\star\|$ against independent ground truth
- ✅ Using identical colormap bounds across all compared methods and reporting raw + relative metrics side by side

### 3. Strawman Baselines & Runtime Disclosure
- ❌ Comparing a GPU-accelerated neural/Taichi/Warp method against a single-threaded Python/NumPy CPU solver and claiming "$500\times$ speedup" without matched-hardware disclosure
- ❌ Artificially forcing an explicit baseline to take tiny $\Delta t$ instead of comparing against standard implicit/PCG/multigrid solvers, or claiming speedup at $10\times$ worse accuracy without showing the accuracy–runtime tradeoff
- ❌ Omitting offline dataset generation cost ($T_{\text{data}}$), network training GPU-hours ($T_{\text{train}}$), or per-scene INR/3DGS fitting time ($T_{\text{fit}}$) when reporting solver speedup
- ❌ Timing GPU kernels without warm-up and explicit device synchronization (`torch.cuda.synchronize()` / `ti.sync()` / `wp.synchronize()`)
- ✅ Offline training (e.g., neural operators, learned surrogates, foundation physics models) and per-scene optimization (e.g., NeRF, 3DGS, per-scene INRs/PINNs) are completely valid paradigms — simply report offline/fit costs separately and transparently alongside online inference latency ($t_{\text{step}}$)
- ✅ Compare against strong paradigm-matched neural and/or classical baselines on matched hardware/precision with honest Accuracy vs. Wall-Clock Time tradeoffs

### 4. Phantom Results & Hidden Rollout Blow-Up
- ❌ Claiming results from files that don't exist or functions never called
- ❌ Reporting TRACKER status as DONE when it's still TODO
- ❌ Truncating time-series rollouts right before energy blow-up, NaN divergence, element inversion ($\det \mathbf{F} \le 0$), or contact interpenetration
- ❌ Applying unacknowledged post-process mesh smoothing, clamping, or shader changes only to "Ours" renders
- ✅ Every claimed number and figure traces to an actual output file, full rollout horizon is reported honestly (including failure onset step if unstable), and rendering setups are identical across methods

### 5. Insufficient Scope & Scope Misrepresentation
- ❌ Reporting a 2-scene or 1D-only toy PDE pilot as "comprehensive physics evaluation"
- ❌ Mislabeling a per-scene optimization result as a "zero-shot generalizable solver", or claiming "exact hard conservation" when only soft physics penalties are used without measuring violation
- ❌ Using words like "unconditionally stable", "robust", "real-time at scale" without stress tests across relevant stiffness, Courant numbers, geometries, or resolutions
- ✅ Per-scene neural fields (NeRF/3DGS/per-scene INRs) and soft physics-informed losses are completely valid when scoped honestly ("per-scene neural field", "physics-regularized surrogate with measured divergence residual X") and backed by exact DoFs, resolutions, horizons, and seeds

## Evaluation Types (must be declared)

| Type | Label | What it means | Claim ceiling |
|------|-------|---------------|---------------|
| Analytical / MMS | `analytical_exact` | Closed-form or manufactured PDE solution | Exact convergence order & accuracy claims |
| High-res Reference Solver | `highres_ref_solver` | Independent classical solver at $\ge 4\times$ resolution | Full numerical accuracy & speedup claims |
| Real Capture / Physical GT | `real_gt` | Real multi-view capture, sensor, or physical measurement | Real-world reconstruction / sim2real claims |
| Simulation Benchmark | `simulation_only` | Standard synthetic scene / PDE benchmark | "In simulation" / benchmark-scoped claims |
| Synthetic Proxy | `synthetic_proxy` | Same-grid or model-derived reference | "Proxy consistency" only |
| Self-Supervised / Residual | `self_supervised_proxy` | Physics/PDE residual only, no solution GT | Residual reduction only (NEVER solution error!) |
| Human / Perceptual Eval | `human_eval` | User study on visual plausibility | Perceptual preference with inter-rater stats |

## Who Checks

The **reviewer model** (different family from executor) performs integrity checks via `/experiment-audit`. The executor collects file paths; the reviewer reads simulation/solver/eval code and raw results directly.

**Never let the executor judge its own experiment integrity.**
