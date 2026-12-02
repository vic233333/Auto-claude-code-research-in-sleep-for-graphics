# Research Brief

> **Template for document-based input to `/idea-discovery-graphics`, `/idea-discovery`, or `/research-pipeline`.** Provide detailed context instead of a one-line prompt.
>
> **Length guideline:** keep the core brief to **1–2 pages (~4–8k chars)**. The research-wiki `query_pack.md` that downstream skills consume is hard-capped at 8,000 chars — an oversized brief crowds out gaps / failed-ideas / paper context. Put long material (full notes, logs, draft text) in separate files and reference them by path.

## Problem Statement
[2-3 paragraphs: What physical, geometric, or numerical bottleneck breaks current classical or neural approaches?]

## Background & Physical / Numerical Frame
- **Field**: [e.g., Computer Graphics, Physics-Based Simulation, Neural Fields & Differentiable Physics, Neural Numerical Methods]
- **Sub-area**: [e.g., frictional contact / IPC, neural PDE preconditioners, dynamic neural fields / 3DGS, Monte Carlo Walk-on-Spheres]
- **Governing PDE / Variational Energy**: [e.g., hyperelasticity $\Psi(\mathbf{F})$, incompressible Navier–Stokes, screened Poisson]
- **Representation & Solver Stack**: [e.g., tet FEM + Newton–PCG, MPM, SIREN / HashGrid, FNO, Taichi / NVIDIA Warp / PyTorch / JAX / PolyFEM / Mitsuba 3]
- **Strong Classical Baselines to Beat**: [e.g., GPU PCG/AMG, SuiteSparse CHOLMOD, IPC Toolkit, Taichi MPM]
- **Key papers I've read**: [3-5 papers]
- **What I already tried & what didn't work**: [Prior solvers/models, failure modes such as element inversion, spectral bias, or slow per-scene fitting]

## Constraints
- **Compute**: [e.g., 1–4x RTX 4090 / A100, 80 GPU-hours]
- **Timeline**: [e.g., 3 months to SIGGRAPH / TOG / NeurIPS deadline]
- **Target venue**: [e.g., SIGGRAPH 2027 / ACM TOG / Eurographics / JCP / CVPR / NeurIPS]

## What I'm Looking For
- [ ] New solver / neural-field / hybrid numerical method from scratch
- [ ] Improvement on existing solver or representation: [which?]
- [ ] Differentiable / inverse physics formulation
- [ ] Theoretical convergence / stability / invariant-preservation guarantee

## Domain Knowledge & Physical Invariants
[Must-preserve invariants: e.g., $\det(\mathbf{F}) > 0$, $d_{\text{pen}} = 0$, energy conservation/dissipation, $\mathrm{SO}(3)$ objectivity, $\nabla \cdot \mathbf{u} = 0$]

## Non-Goals
[What you explicitly do NOT want: e.g., brittle soft-penalty PINNs without classical baseline speedup, single-scene overfits]

## Existing Results (if any)
[Preliminary 1D/2D MMS plots, timing breakdowns, failure videos/renders — even negative results help]
