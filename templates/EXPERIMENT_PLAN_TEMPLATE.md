# Experiment Plan

> **Template for Workflow 1.5 (`/experiment-bridge`) and `/solver-benchmark`.** Fill in, save as `refine-logs/EXPERIMENT_PLAN.md`, then run `/experiment-bridge`.

**Problem**: [What physical, geometric, or numerical bottleneck does your method solve?]
**Method Thesis**: [One-sentence description of your formulation / representation / solver]

## Claim Map

| Claim | Why It Matters | Minimum Convincing Evidence | Linked Blocks |
|-------|----------------|----------------------------|---------------|
| C1: [Accuracy–Runtime Pareto / Capability claim] | [Why] | [MMS convergence + GPU classical Pareto win] | B1, B2 |
| C2: [Physical invariant / Long-horizon / OOD claim] | [Why] | [5x horizon energy/inversion check + wild geometry] | B3, B4 |

## Experiment Blocks

### Block 1: Analytical / MMS Convergence & Invariants
- **Claim tested**: C1, C2
- **PDE / Scene / Analytical GT**: [e.g., 2D manufactured elasticity / Taylor–Green vortex / twisting prism, $\ge 4\times$ fine reference]
- **Compared systems**: [Your method vs. Classical FEM/PCG/IPC vs. Neural Baseline]
- **Metrics**: [Relative $L_2$/$H^1$ error, log-log convergence slope $p$, energy drift, $\det(\mathbf{F}) \le 0$ count]
- **Setup details**: [Resolutions $h$, timesteps $\Delta t$, precision `fp32`/`fp64`, solver `rtol`, seeds]
- **Success criterion**: [e.g., "Expected convergence order, zero element inversions, <1% energy drift over $5T$"]
- **Priority**: MUST-RUN

### Block 2: Main 3D Benchmarks & Accuracy–Runtime Pareto
- **Claim tested**: C1
- **Scenes / Geometries**: [e.g., 3D high-DoF contact / Thingi10K wild meshes / turbulent flow]
- **Compared systems**: [Strong GPU/C++ classical baseline (Taichi/Warp/AMG/IPC), SOTA neural solver, Ours]
- **Metrics**: [Primary: Error vs. synchronized `ms/step` & peak VRAM. Disclose offline $T_{\text{data}} + T_{\text{train}} + T_{\text{fit}}$]
- **Success criterion**: [e.g., "> 5x wall-clock speedup at iso-accuracy on matched GPU"]
- **Priority**: MUST-RUN

### Block 3: Component & Discretization Ablation
- **Claim tested**: C1 (novelty isolation)
- **Compared systems**: [Full method, w/o structure-preserving ansatz,SIREN vs HashGrid, coarse classical only]
- **Success criterion**: [Each novel component demonstrably improves Pareto frontier or stability]
- **Priority**: MUST-RUN

### Block 4: Stress Tests & Visual/Temporal Sequence (for Teaser + Supplemental Video)
- **Claim tested**: C2
- **Regimes**: [Extreme stiffness $\nu \to 0.499$, large CFL, unseen BCs/geometries, synchronized 1080p render]
- **Priority**: MUST-RUN (for SIGGRAPH / TOG / CVPR)

## Run Order

| Milestone | Goal | Runs | Decision Gate | Cost |
|-----------|------|------|---------------|------|
| M0: Sanity & MMS | Verify PDE, BCs, no inverse crime | 1D/2D toy + single-tet | Converges & $\det\mathbf{F}>0$? | ~0.5h |
| M1: Classical Baselines | Tuned GPU/C++ reference + timing sync | Block 1-2 refs | Fair `ms/step` & GT ready? | ~3h |
| M2: Main Pareto | Full method across 3D scenes | Block 2 | Pareto-dominates baseline? | ~8h |
| M3: Ablations & Stress | Invariants, stiffness, video renders | Block 3-4 | Zero blow-up / flicker? | ~6h |

## Compute Budget
- **Total estimated GPU-hours**: ~17.5h
- **Hardware & Stack**: [e.g., 2x RTX 4090, PyTorch + NVIDIA Warp + Mitsuba 3]
- **Biggest bottleneck**: [e.g., high-res classical reference generation / 3D rendering]

## Risks
- **Risk**: [e.g., fp32 floor saturates fine-grid convergence or unamortized per-scene fit time] → **Mitigation**: [e.g., mixed-precision residual evaluation / amortize across BC family]
