# Narrative Report: [Your Paper Title]

> **Template for Workflow 3 (`/paper-writing`).** Fill in all sections, then run `/paper-writing "NARRATIVE_REPORT.md"`.

## Core Story
[2-3 paragraphs: physical/numerical problem, continuous-to-discrete/neural approach, key invariant/Pareto finding, contribution]

## Claims
1. **[Main Pareto / Capability claim]**: [Statement with quantitative & visual evidence]
2. **[Convergence / Invariant / Generalization claim]**: [Statement with MMS, energy/inversion, or OOD evidence]

## Experiments & Numerical Benchmarks

### Setup
- **Governing Physics / PDEs**: [Equations, material parameters, boundary conditions]
- **Representations & Solvers**: [Ours vs. strong GPU/C++ classical solvers & neural baselines]
- **Scenes / Geometries**: [1D/2D MMS + 3D scenes / Thingi10K / benchmarks, DoF counts]
- **Hardware & Precision**: [GPU/CPU models, `fp32`/`fp64`, synchronized timing protocol, offline training/fit hours]

### Experiment 1: [MMS Convergence & Physical Invariants]
[What you tested and why]

| Method | Rel. $L_2$ Error | Energy Drift (%) | Inverted Elem. ($\det\mathbf{F}\le 0$) | `ms/step` (GPU) | Offline Fit/Train |
|--------|------------------|------------------|----------------------------------------|-----------------|-------------------|
| Classical GPU Ref | X.XXe-3 | X.XX% | 0 | XX.X | 0 |
| **Ours** | **X.XXe-3** | **X.XX%** | **0** | **X.X** | X.Xh / Xs |

**Interpretation**: [What the numbers and visual rollouts show, including amortization break-even]

### Experiment 2: [3D Stress Tests & Ablations]
[Repeat pattern]

## Figures & Supplemental Video
1. **Figure 1 (Teaser)**: [Flagship 3D scene, zoom-in insets, runtime/DoF summary]
2. **Figure 2–4**: [Method schematic, MMS log-log convergence + energy trace, Pareto curve + shared-colorbar error maps]
3. **Table 1**: [Full scene statistics: DoFs, $\Delta t$, substeps, VRAM, offline cost, `ms/step`]
4. **Supplemental Video**: [Key dynamic rollouts and failure boundary clip]

## Known Weaknesses & Failure Regimes
- [Limitation 1: e.g., topological tearing not supported / fp32 floor beyond $512^3$]
- [Limitation 2]

## Related Work
- **[Classical Discretizations & Solvers]**: [Key FEM/MPM/IPC/Multigrid/WoS papers, how you differ]
- **[Neural Fields, Neural Operators & Differentiable Physics]**: [Key INR/3DGS/FNO/PINN papers, how you differ]

## Proposed Title
[Title]

## Target Venue
[SIGGRAPH / ACM TOG / Eurographics / JCP / CVPR / NeurIPS] [Year]
