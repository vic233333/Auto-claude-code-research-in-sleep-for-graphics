# Project: {project-name}

## Pipeline Status

```yaml
stage: idle          # idle | idea-discovery | implementation | simulation-or-training | review | paper
idea: ""             # Current idea title (one line)
domain_frame: ""     # Governing PDE/energy + representation (FEM/MPM/INR/3DGS/Operator) + solver
target_venue: ""     # SIGGRAPH | ACM_TOG | EUROGRAPHICS | JCP | CVPR | NeurIPS | ICLR
contract: ""         # Path to research_contract.md (e.g., idea-stage/docs/research_contract.md)
current_branch: ""   # Git branch for this idea
baseline: ""         # Strong classical / neural baseline Pareto numbers (error @ ms/step)
training_status: idle  # idle | running | complete | failed
language: zh         # en | zh — controls skill output language (see shared-references/output-language.md)
active_tasks: []
next: ""             # Concrete next step
last_updated: ""     # YYYY-MM-DD HH:mm — auto-updated by skills on every output write
```

## Simulation & Rendering Stack

- **Physics / Numerical Backend**: {e.g., Taichi / NVIDIA Warp / PyTorch / JAX / PolyFEM / IPC Toolkit / Eigen C++}
- **Rendering / Visualization**: {e.g., Mitsuba 3 / Blender Python / Polyscope / PyVista}
- **Precision & Timing**: {e.g., fp32 neural + fp64 residual check; always synchronize CUDA/Warp/Taichi timers}

## Physical Invariants & Project Constraints

- {e.g., Relevant invariants or evaluation targets: det(F) > 0, OOD geometry/BC generalization, temporal coherence, or matched-hardware Pareto}
- {e.g., Paradigm-matched baselines (neural operators / neural fields / generative models and/or GPU/C++ classical solvers), with offline training / fit costs disclosed transparently}

## Non-Goals

- {Explicitly list any out-of-scope directions or constraints — leave blank if open to classical, hybrid, operator-learning, neural-field, and generative approaches}

## Compute Budget

- {budget details, e.g., "2x RTX 4090 local + 4x A100 for 24h via vast.ai"}
