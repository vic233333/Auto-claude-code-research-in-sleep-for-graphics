---
name: idea-discovery-graphics
description: "Workflow 1 adaptation for Computer Graphics, Physics-Based Simulation, Neural Fields & Differentiable Physics, and Neural Numerical Methods (PDE Solvers / Neural Operators). Orchestrates graphics- and computational-physics-aware literature survey, idea generation, 1D/2D manufactured-solution pilot design, classical-prior-art novelty check, and SIGGRAPH/TOG/JCP-grade critical review. Use when user says \"图形学找idea\", \"物理仿真选题\", \"神经场物理仿真\", \"神经数值方法找方向\", \"graphics idea discovery\", \"physics simulation ideas\", \"neural PDE / neural field ideation\", or wants publishable directions in simulation, geometry, rendering-physics coupling, or scientific ML."
argument-hint: "[graphics-simulation-or-neural-pde-direction]"
allowed-tools: Bash(*), Read, Write, Edit, Grep, Glob, WebSearch, WebFetch, Skill, mcp__codex__codex, mcp__codex__codex-reply
---

# Graphics, Physics Simulation & Neural Numerical Methods Idea Discovery

> **Before each reviewer slot**, follow [Selectable Reviewers](../shared-references/reviewer-backends.md):
> resolve invocation → `.aris/reviewer.json` → Claude Code default (Codex MCP)
> with `reviewer_route.py` through the canonical helper resolver, preserving this
> slot's tier, fresh contexts, source/image inputs and deterministic gates.
> Codex examples/pins below apply only to `backend=codex`; other routes use their
> own first-call/reply contract. Save the route and actual returned identity;
> unavailable selections are `REVIEW_UNAVAILABLE`. Classify acceptance from actual
> families/completion/scope. Forward invocation reviewer/model/effort overrides
> to reviewer-bearing children. Generation workers are unchanged.

Orchestrate a graphics-, simulation-, and numerical-PDE-grounded idea discovery workflow for: **$ARGUMENTS**

Read [`../shared-references/graphics-simulation-protocol.md`](../shared-references/graphics-simulation-protocol.md) before framing ideas or pilots.

## Overview

This skill chains five sub-skills into a domain-native pipeline:

```
/research-lit → /idea-creator (graphics/PDE framing) → /novelty-check → /research-review → /research-refine-pipeline
  (survey)         (invariants + Pareto filter)         (modern + classic)  (SIGGRAPH/JCP bar)  (method + benchmark plan)
```

Every phase is anchored to **physical, geometric, and numerical reality** rather than generic ML benchmark chasing:
- **Governing Physics / PDE / Variational Principle**: elastodynamics, hyperelasticity ($\Psi(\mathbf{F})$), frictional contact/IPC, incompressible Navier–Stokes / Euler fluids, multiphase / viscoelasticity / shells / rods / cloth, Helmholtz / Poisson / biharmonic, Monte Carlo radiative/PDE transport (Walk-on-Spheres), inverse material/lighting/geometry estimation
- **Spatial & Neural Representation**: tetrahedral/surface FEM, Eulerian MAC grid, MPM particles+grid, BEM, coordinate INR (SIREN / WIRE / Fourier features), multi-resolution HashGrid, 3D Gaussian Splatting / RBF kernels, Neural Operators (FNO / DeepONet / Geo-FNO / MeshGraphNets), reduced-order / subspace bases
- **Time Integration & Solver Coupling**: implicit Newton–PCG / Cholesky / AMG, symplectic / variational integrators, explicit CFL-limited schemes, neural preconditioners / coarse-grid correctors, per-scene variational PINN/INR optimization, autoregressive vs. space-time rollout
- **Physical Invariants**: energy conservation / monotone dissipation, linear & angular momentum conservation, $\mathrm{SO}(3)$ frame indifference, $\det(\mathbf{F}) > 0$ inversion-free guarantees, $d_{\text{pen}} = 0$ intersection-free contact, $\nabla \cdot \mathbf{u} = 0$ incompressibility, Eikonal $\|\nabla \phi\| = 1$
- **Accuracy–Runtime–Memory Pareto**: honest wall-clock speedup AND error against strong GPU/C++ classical solvers (Taichi, NVIDIA Warp, PolyFEM, IPC Toolkit, AMGCL, SuiteSparse, JAX-CFD, Mitsuba 3), with full accounting of offline training / data generation / per-scene fitting costs

## Constants

- **MAX_PILOT_IDEAS = 3** — Validate at most 3 top ideas via fast 1D/2D analytical or toy-3D pilots
- **PILOT_MAX_HOURS = 2** — Keep pilots lightweight (1D/2D manufactured solutions, single-tet inversion test, 2D vortex/cantilever/contact benchmark) before scaling to million-DoF 3D scenes
- **AUTO_PROCEED = true** — When `true`, report the strongest invariant-preserving, Pareto-credible choice and continue in the same turn
- **REVIEWER_MODEL = `gpt-6-astra`** — External reviewer model via Codex MCP
- **TARGET_VENUES = `SIGGRAPH, SIGGRAPH_ASIA, ACM_TOG, EUROGRAPHICS, SCA, SGP, JCP, CMAME, CVPR, NeurIPS, ICLR, ICML`** — Default venue lens

> Override inline, e.g. `/idea-discovery-graphics "neural preconditioner for stiff cloth contact" — focus venues: SIGGRAPH, ACM_TOG` or `/idea-discovery-graphics "grid-free neural Walk-on-Spheres for variable-coefficient PDEs" — focus venues: SIGGRAPH, JCP`

## Phase 0: Freeze the Graphics & Physics Problem Frame

Extract or infer this **Graphics & Physics Problem Frame** from `$ARGUMENTS`, `RESEARCH_BRIEF.md` (if present), and local project files:

- **Physical / Geometric Domain**: elastodynamics, fluid dynamics, contact/cloth/hair, geometry processing/SDF, inverse physics, neural rendering + physics, general PDE solver
- **Governing Equation / Energy**: continuous PDE, boundary conditions ($\Gamma_D, \Gamma_N$), variational functional
- **Representation Class**: mesh / grid / MPM / point cloud / INR / HashGrid / 3DGS / Neural Operator / hybrid
- **Target Bottleneck**: ill-conditioned linear solves, CFL timestep restriction, element inversion / self-penetration, MLP spectral bias on sharp shocks/creases, generalization across geometries/BCs, memory scaling $O(N^3)$, lack of differentiability through contact/remeshing
- **Target Classical Baseline**: exact classical solver(s) the idea must beat on Accuracy–Runtime Pareto or capability (e.g., IPC, AMG-PCG, MPM, WoS, FEniCS, Taichi/Warp)
- **Compute & Software Stack**: Taichi, NVIDIA Warp, PyTorch, JAX, CUDA/C++, PolyFEM, Mitsuba 3, Blender/Polyscope
- **Target Venue Tier**: Graphics (`SIGGRAPH` / `ACM_TOG` / `EG` / `SCA` / `SGP`), Computational Physics (`JCP` / `CMAME` / `SISC`), or Vision/ML (`CVPR` / `NeurIPS` / `ICLR` / `ICML`)

Write this frame to working notes before Phase 1.

## Phase 1: Graphics & Computational Physics Literature Survey

Invoke `/research-lit` covering both preprints (`cs.GR`, `physics.comp-ph`, `math.NA`, `cs.CV`, `cs.LG`) and published ACM/EG/Elsevier/SIAM venues:

```
/research-lit "$ARGUMENTS — focus venues: SIGGRAPH, ACM TOG, Eurographics, SCA, SGP, IEEE TVCG, JCP, CMAME, CVPR, NeurIPS, ICLR, ICML — arXiv categories: cs.GR, physics.comp-ph, math.NA" — sources: all, semantic-scholar, gemini — composed: idea-stage/IDEA_REPORT.md
```

### Build a Discretization × Representation × Invariant Matrix

For each key paper, classify:

| Axis | Examples |
|------|----------|
| Physics / PDE | Neo-Hookean elasticity, frictional IPC, incompressible Euler/NS, Poisson/biharmonic, Eikonal |
| Representation | Tet mesh, MAC grid, MPM, SIREN/HashGrid, 3DGS, FNO/MeshGraphNet, WoS |
| Solver / Coupling | Newton–PCG, ADMM, XPBD, neural preconditioner, subspace INR, autoregressive operator |
| Hard Invariants | $\det\mathbf{F}>0$, $d_{\text{pen}}=0$, $\nabla\cdot\mathbf{u}=0$, $\mathrm{SO}(3)$ objectivity, symplectic, none (soft loss) |
| Regime: Per-scene vs. Generalizable | Per-scene optimization, shape-conditioned, zero-shot operator across BCs/geometries |
| Classical Baseline Compared | GPU PCG/AMG, CHOLMOD, IPC, MPM, or weak CPU baseline? |
| Failure Mode | Spectral bias smoothing, long-rollout blow-up, OOD geometry failure, unamortized training cost |

## Phase 2: Domain-Anchored Idea Generation & Filtering

Invoke `/idea-creator` with the Graphics & Physics Problem Frame:

```
/idea-creator "$ARGUMENTS — graphics/physics frame: [paste Problem Frame] — focus venues: SIGGRAPH, ACM TOG, Eurographics, JCP, NeurIPS, CVPR — require exact continuous-to-discrete formulation, hard or provable invariant handling, fair GPU/C++ classical solver baselines, and 1D/2D analytical/MMS pilot design"
```

### Strong Graphics & Neural-Numerical Idea Patterns (Prefer)

- **Hybrid neural–classical coupling with exact guarantees**: e.g., neural spectral/multigrid preconditioners or neural warm-starts inside Newton–PCG where convergence to exact discrete residual tolerance $\epsilon$ is still guaranteed.
- **Structure-preserving neural representations**: divergence-free vector potentials ($\mathbf{u} = \nabla \times \boldsymbol{\psi}$), symplectic / port-Hamiltonian /GENERIC neural integrators, polyconvex + $\mathrm{SO}(3)$-frame-indifferent neural constitutive laws, barrier-certified collision-free neural subspace deformations.
- **Overcoming spectral bias & topological rigidity**: adaptive HashGrid / wavelet / discontinuous Galerkin / moving-kernel (Gaussian/RBF) neural fields capturing shocks, vortices, fractures, codimensional shells/strands, and sharp creases.
- **Grid-free & Monte Carlo neural PDE methods**: neural control variates, neural Green's functions, or cached boundary/interior fields accelerating Walk-on-Spheres / Walk-on-Stars without meshing wild CAD geometry.
- **Differentiable physics & inverse problems**: resolving gradient discontinuities / stiffness / memory bottlenecks in contact, remeshing, or multi-physics coupling to recover material fields ($E(\mathbf{x}), \nu(\mathbf{x})$) or control policies from visual observations.

### Weak / Trap Idea Patterns (Reject or Heavily Downrank)

- **"Slap an MLP / PINN with 6 soft loss weights $\sum \lambda_i \mathcal{L}_i$ onto a well-solved linear PDE"** — slower and 3 orders of magnitude less accurate than a 5ms multigrid/Cholesky solve.
- **"100× speedup" that only exists against single-threaded Python/SciPy** — collapses as soon as compared to Taichi / Warp / cuSPARSE / AMGCL on the same GPU.
- **Single-scene / single-BC overfitting pitched as a "neural solver"** — where training takes 4 GPU-hours to reproduce a simulation that runs classically in 30 seconds.
- **Purely visual plausible motion with unmeasured physics** when the claim is numerical accuracy, OR purely $L_2$ numbers on smooth blobs that erase all visual vortices / wrinkles / contact crispness.

## Phase 3: 1D/2D Analytical & Toy-Geometry Pilot Design

Before committing to heavy 3D assets, design (and when local code/GPU permits, execute) a **fast falsifiable pilot ($\le 2$ hours)**:

- **Numerical PDE / Operator ideas**: 1D Burgers/advection shock test, 2D Poisson/Helmholtz with L-shaped singularity or high-contrast coefficients, or 2D Taylor–Green / Karman vortex street — check log-log convergence, spectral error, and $5\times$ horizon rollout stability.
- **Solid / Contact Simulation ideas**: single-tetrahedron extreme compression/inversion recovery ($\det\mathbf{F} = -1 \to +1$), 2D cantilever beam large-bending energy conservation, twisting prism, or two-body stiff impact.
- **Neural Field / Geometry ideas**: 2D/3D SDF with sharp corners + thin plates (check Eikonal residual $\|\|\nabla \phi\| - 1\|$ and normal error) or low-res dynamic sequence temporal flicker check.

## Phase 4: Classical + Modern Novelty Check

For each surviving idea, run `/novelty-check`:

```
/novelty-check "[idea description + PDE/variational form + representation + solver mechanism + classical numerical/graphics prior-art terms]"
```

**Crucial Graphics & Numerical Analysis Rule**: Search **both** 2023–2026 neural papers AND **classical graphics / scientific computing terminology** (e.g., algebraic multigrid, deflation, Krylov recycling, modal/subspace dynamics, cubature, radial basis functions, Moving Least Squares, Trefftz/BEM, Chorin projection, symplectic variational integrators). Do not let ML jargon disguise a well-known 1995 numerical method unless the neural adaptation genuinely unlocks a new regime!

## Phase 5: External SIGGRAPH / TOG / JCP Critical Review & Refinement

Invoke `/research-review` framed as a **Senior SIGGRAPH / ACM TOG / JCP / NeurIPS (AI4Science) Reviewer**:

```
/research-review "[top surviving idea(s) + Problem Frame + classical baselines + pilot results/plan — review at SIGGRAPH/TOG & JCP rigor]"
```

Ask the reviewer to stress-test:
1. Does a tuned classical GPU/C++ solver beat this on the Accuracy–Runtime Pareto curve?
2. Are boundary conditions, conservation laws, and geometric validity ($\det\mathbf{F}>0$, non-penetration) enforced or wished away?
3. What happens on wild geometry (slivers, open boundaries), high stiffness / $\mathrm{Re}$, or $10\times$ rollout horizons?
4. What single flagship visual + quantitative demo (Teaser + Supplemental Video) would make a SIGGRAPH/TOG or NeurIPS reviewer champion this paper?

Then pass the top validated idea into `/research-refine-pipeline` to produce `refine-logs/FINAL_PROPOSAL.md` and `refine-logs/EXPERIMENT_PLAN.md`, and compile `idea-stage/IDEA_REPORT.md`.
