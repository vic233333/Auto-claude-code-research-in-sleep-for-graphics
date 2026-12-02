# Paper Plan

> **Template for Workflow 3 — skip planning phase.** Fill in, then run `/paper-writing "PAPER_PLAN.md"`.

## Metadata
- **Title**: [Title]
- **Venue**: [SIGGRAPH / ACM_TOG / SIGGRAPH_CONF / EUROGRAPHICS / JCP / CVPR / NeurIPS / ICLR]
- **One-sentence contribution**: [Core physical / numerical / neural-field takeaway]

## Claims-Evidence Matrix
| # | Claim | Evidence | Section |
|---|-------|----------|---------|
| C1 | [Main solver / representation / Pareto claim] | [Teaser Fig 1, Table 1, Fig 4 Pareto] | §4, §5 |
| C2 | [Physical invariant / convergence / stress-test claim] | [Theorem 1, Fig 3 MMS & energy drift, Video] | §3, §5 |

## Section Plan

### 1. Introduction (~1.5 pages, incl. Page-1 `\begin{teaserfigure}` for SIGGRAPH/TOG)
- **What**: [specific physical/numerical contribution]
- **Why**: [why classical solvers stall or prior neural fields fail]
- **How**: [continuous formulation → representation → solver coupling]
- **Result**: [headline speedup / DoFs / accuracy / invariant guarantee]

### 2. Related Work (~1–1.5 pages)
- [Classical Numerical Solvers / Discretizations]: [FEM/MPM/IPC/Multigrid/WoS, gap]
- [Neural Fields / Neural Operators / Differentiable Physics]: [INR/3DGS/PINN/FNO, gap]

### 3. Continuous Formulation & Preliminaries (~1.5 pages)
- [Governing PDE / variational energy, boundary conditions, physical invariants]

### 4. Discretization, Neural Representation & Solver (~2.5 pages)
- [Spatial/neural parameterization, hard/weak constraint handling, time-stepping / algorithm]

### 5. Validation, Benchmarks & Visual Results (~3 pages)
- [MMS convergence & invariants, Accuracy–Runtime Pareto vs. GPU classical baselines, 3D stress tests, ablations]

### 6. Conclusion & Limitations (~0.5 pages)
- [Summary, concrete failure regimes / limitations, future directions]

## Figure & Supplemental Video Plan
| # | Type | Description | Auto? |
|---|------|-------------|:-----:|
| Fig 1 | Teaser (`teaserfigure`) | Flagship 3D physics + baseline comparison + runtime/DoF callout | render + illustration |
| Fig 2 | Pipeline / Schematic | Continuous PDE → Neural/Discrete Representation → Solver step | `figure-spec` / illustration |
| Fig 3 | Log-log + Trace | MMS convergence order + long-horizon energy/invariant trajectory | `paper-figure` (matplotlib) |
| Fig 4 | Pareto + Gallery | Accuracy vs. `ms/step` Pareto + 3D zoom-in crops with shared colorbar | `paper-figure` + render |
| Table 1 | Scene Breakdown | Scene DoFs, $\Delta t$, VRAM, offline fit/train time, `ms/step`, error | LaTeX |
| Video | Supplemental MP4 | 3–5 min synchronized rollouts (`1×` speed + stress tests via `/supplemental-video`) | `/supplemental-video` |

## Key References
1. [Author et al., "Title", ACM Trans. Graph. (SIGGRAPH) / JCP / NeurIPS Year]
2. [...]
