# Research Brief

> **Template for document-based input to `/idea-discovery-graphics`, `/idea-discovery`, or `/research-pipeline`.** Provide detailed context instead of a one-line prompt.
>
> **Length guideline:** keep the core brief to **1–2 pages (~4–8k chars)**. The research-wiki `query_pack.md` that downstream skills consume is hard-capped at 8,000 chars — an oversized brief crowds out gaps / failed-ideas / paper context. Put long material (full notes, logs, draft text) in separate files and reference them by path.

## Problem Statement
[2-3 paragraphs: What physical, geometric, or numerical bottleneck breaks current classical or neural approaches?]

## Background & Physical / Modeling Frame
- **Field**: [e.g., Computer Graphics, Physics-Based Simulation, Operator Learning / Physics-ML, Neural Fields & Differentiable Physics, Neural Numerical Methods]
- **Sub-area**: [e.g., neural operators for 3D elastodynamics/fluids, frictional contact / IPC, dynamic neural fields / 3DGS + physics, neural preconditioners, generative 4D physics, Walk-on-Spheres]
- **Governing PDE / Variational Energy / Data Regime**: [e.g., hyperelasticity $\Psi(\mathbf{F})$, incompressible Navier–Stokes, PDEBench / MeshGraphNets / multi-view capture]
- **Representation & Software Stack**: [e.g., FNO / DeepONet / MeshGraphNets / Transformer, SIREN / HashGrid / 3DGS, tet FEM / MPM / MAC grid; PyTorch / JAX / Taichi / NVIDIA Warp / PolyFEM / Mitsuba 3]
- **Strong Paradigm-Matched Baselines**: [e.g., FNO / Geo-FNO / MeshGraphNets / Transolver / 3DGS and/or GPU PCG/AMG, CHOLMOD, IPC Toolkit, Taichi MPM]
- **Key papers I've read**: [3-5 papers]
- **What I already tried & what didn't work**: [Prior solvers/models and observed failure modes: rollout drift, OOD geometry drop, spectral bias, element inversion, training/fit cost, etc.]

## Constraints
- **Compute**: [e.g., 1–4x RTX 4090 / A100, 80 GPU-hours]
- **Timeline**: [e.g., 3 months to SIGGRAPH / TOG / NeurIPS / CVPR deadline]
- **Target venue**: [e.g., SIGGRAPH 2027 / ACM TOG / Eurographics / JCP / CVPR / NeurIPS / ICLR]

## What I'm Looking For
- [ ] Operator learning / learned physics surrogate / PDE foundation model
- [ ] New classical or hybrid neural–classical solver / discretization
- [ ] Neural field / 3DGS + differentiable or inverse physics
- [ ] Generative / RL physics-based dynamics & animation
- [ ] Improvement on existing method or codebase: [which?]
- [ ] Theoretical convergence / stability / generalization analysis

## Domain Knowledge & Physical Priors
[Relevant invariants, symmetries, or constraints: e.g., $\det(\mathbf{F}) > 0$, contact fidelity, energy behavior, $\mathrm{SO}(3)$ equivariance, $\nabla \cdot \mathbf{u} = 0$, OOD geometry/BC transfer]

## Non-Goals
[Explicitly list anything you do NOT want to work on — leave blank if open to classical, hybrid, operator-learning, neural-field, PINN, and generative approaches]

## Existing Results (if any)
[Preliminary 1D/2D MMS plots, timing breakdowns, failure videos/renders — even negative results help]
