# Experiment Plan

> **Template for Workflow 1.5 (`/experiment-bridge`) and `/solver-benchmark`.** Fill in, save as `refine-logs/EXPERIMENT_PLAN.md`, then run `/experiment-bridge`.

**Problem**: [What physical, geometric, or numerical bottleneck does your method solve?]
**Method Thesis**: [One-sentence description of your formulation / representation / solver]

## Claim Map

| Claim | Why It Matters | Minimum Convincing Evidence | Linked Blocks |
|-------|----------------|----------------------------|---------------|
| C1: [Main accuracy / capability / Pareto claim] | [Why] | [Strong paradigm-matched neural &/or classical baselines] | B1, B2 |
| C2: [Generalization / invariant / visual-temporal claim] | [Why] | [OOD/rollout stability, invariants, or wild-geometry stress tests] | B3, B4 |

## Experiment Blocks

### Block 1: Main Anchor Benchmarks & Accuracy–Runtime Comparison
- **Claim tested**: C1
- **Scenes / PDEs / Datasets**: [e.g., 3D high-DoF contact / PDEBench / MeshGraphNets / Thingi10K / multi-view capture]
- **Compared systems**: [Strong neural/operator/neural-field baselines (FNO, MeshGraphNets, Transolver, 3DGS, etc.) AND/OR GPU/C++ classical baselines (Taichi/Warp/AMG/IPC), Ours]
- **Metrics**: [Primary: Rel. $L_2$/$H^1$/Chamfer/PSNR vs. synchronized `ms/step` & peak VRAM. Disclose offline $T_{\text{data}} + T_{\text{train}}$ or per-scene $T_{\text{fit}}$ transparently]
- **Success criterion**: [e.g., "Outperforms neural baselines on OOD accuracy and/or Pareto-improves online inference speed at target accuracy"]
- **Priority**: MUST-RUN

### Block 2: Verification & Physical Consistency (Match to Paradigm)
- **Claim tested**: C1, C2
- **Verification target**: [For solvers: 1D/2D MMS convergence order & energy/$\det\mathbf{F}>0$ invariants; for operator learning / surrogates: zero-shot resolution transfer, OOD BC/geometry generalization & multi-step rollout stability; for neural fields/3DGS: geometry/Eikonal + temporal consistency]
- **Setup details**: [Resolutions $h$, timesteps $\Delta t$, precision `fp32`/`fp64`, tolerances/hyperparameters, seeds]
- **Success criterion**: [e.g., "Expected convergence order / stable $5\times$ rollout / strong OOD transfer"]
- **Priority**: MUST-RUN

### Block 3: Component, Architecture & Discretization Ablation
- **Claim tested**: C1 (novelty isolation)
- **Compared systems**: [Full method vs. key architectural/operator/loss/discretization ablations (e.g., backbone choice, physics-loss weight, rollout curriculum, hard vs. soft constraint, hybrid vs. standalone)]
- **Success criterion**: [Each novel component demonstrably improves accuracy, stability, generalization, or efficiency]
- **Priority**: MUST-RUN

### Block 4: Stress Tests & Visual/Temporal Sequence (for Teaser + Supplemental Video)
- **Claim tested**: C2
- **Regimes**: [Extreme stiffness $\nu \to 0.499$, high $\mathrm{Re}$/CFL, unseen BCs/geometries, synchronized 1080p render]
- **Priority**: MUST-RUN (for SIGGRAPH / TOG / CVPR)

## Run Order

| Milestone | Goal | Runs | Decision Gate | Cost |
|-----------|------|------|---------------|------|
| M0: Sanity / Toy Pilot | Verify pipeline, GT integrity, no inverse crime | 1D/2D toy or small split | Loss/error behaves & physically sane? | ~0.5h |
| M1: Strong Baselines | Reproduce neural &/or GPU/C++ classical baselines | Block 1-2 baselines | Fair metrics & synced timing ready? | ~3h |
| M2: Main Results | Full method across main scenes / benchmarks | Block 1-2 | Clear win on primary claim? | ~8h |
| M3: Ablations & Stress | Ablations, OOD/rollout stress & video renders | Block 3-4 | Clean ablations & stable visuals? | ~6h |

## Compute Budget
- **Total estimated GPU-hours**: ~17.5h
- **Hardware & Stack**: [e.g., 2x RTX 4090, PyTorch + NVIDIA Warp + Mitsuba 3]
- **Biggest bottleneck**: [e.g., high-res classical reference generation / 3D rendering]

## Risks
- **Risk**: [e.g., fp32 floor saturates fine-grid convergence or unamortized per-scene fit time] → **Mitigation**: [e.g., mixed-precision residual evaluation / amortize across BC family]
