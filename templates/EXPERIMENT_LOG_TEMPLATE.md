# Experiment Log

> **Complete record of all simulation, solver, neural-field, and training runs in this project.** Every run gets an entry — successful or not (including blow-ups, element inversions, and negative ablations).
>
> **How it differs from EXPERIMENT_TRACKER.md:** The tracker (in `refine-logs/`) is an execution checklist (TODO → RUNNING → DONE). This log is a permanent record with full numerical/physical metrics, configs, hardware/precision details, and reproduction commands.
>
> **Update rule:** Write an entry immediately after each run completes. Do not batch entries or wait until "later."

## Experiment: [Descriptive Name]

**Date**: YYYY-MM-DD
**Idea**: [Which idea from IDEA_CANDIDATES.md]
**Goal**: [What claim, invariant, or Pareto point this run tests]

### Setup
- **Method / Solver**: [Discretization / neural representation / integrator]
- **Scene / PDE & Reference GT**: [Geometry, DoFs, $\Delta t$, analytical MMS or $\ge 4\times$ high-res reference]
- **Classical / Neural Baseline**: [What you compare against]
- **Hardware & Precision**: [GPU/CPU model, `fp32`/`fp64`, synchronized timer used?]
- **Config**: [Path to config file, solver tolerances `rtol`/`atol`, seeds]

### Results

| Method | Scene / DoFs | Rel. $L_2$ / PSNR / CD | Energy Drift / Inversions | `ms/step` | Offline Train/Fit | Peak VRAM |
|--------|--------------|------------------------|---------------------------|-----------|-------------------|-----------|
| Classical Baseline | [scene / DoFs] | [number] | [drift / 0 inv] | [ms] | 0 | [GB] |
| Ours | [scene / DoFs] | [number] | [drift / 0 inv] | [ms] | [time] | [GB] |

### Verdict
- **Supports claim?** [Yes / Partially / No]
- **Physical & visual sanity**: [Any blow-up, penetration, spectral smoothing, or temporal flicker?]
- **Key takeaway**: [One sentence — what did we learn?]

### Reproduction
```bash
# Command to reproduce this simulation / training / benchmark run
python run_benchmark.py --config configs/exp01.yaml --precision fp32 --seed 42
```

### Logs / Renders / WandB
- Output / VTK / Render dir: [path]
- WandB URL (if applicable): [link]

---

## Experiment: [Next Experiment Name]

...
