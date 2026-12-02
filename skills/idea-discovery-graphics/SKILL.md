---
name: idea-discovery-graphics
description: "Workflow 1 adaptation for Computer Graphics, Physics-Based Simulation, Neural Fields & Differentiable Physics, Operator Learning & Physics-ML Surrogates, and Neural Numerical Methods. Orchestrates graphics-, physics-, and SciML-aware literature survey, idea generation across classical, hybrid, operator-learning, neural-field, and generative paradigms, fast 1D/2D pilot design, classical+modern novelty check, and SIGGRAPH/TOG/JCP/CVPR/NeurIPS critical review. Use when user says \"图形学找idea\", \"物理仿真选题\", \"神经场物理仿真\", \"神经数值方法找方向\", \"operator learning 找方向\", \"graphics idea discovery\", \"physics simulation ideas\", \"neural PDE / neural field ideation\", or wants publishable directions in simulation, geometry, rendering-physics coupling, operator learning, or scientific ML."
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

Orchestrate a graphics-, simulation-, neural-field-, and physics-ML-grounded idea discovery workflow for: **$ARGUMENTS**

Read [`../shared-references/graphics-simulation-protocol.md`](../shared-references/graphics-simulation-protocol.md) before framing ideas or pilots.

## Overview

This skill chains five sub-skills into a domain-native pipeline:

```
/research-lit → /idea-creator (graphics/SciML framing) → /novelty-check → /research-review → /research-refine-pipeline
  (survey)         (physics + ML paradigm-aware)          (modern + classic)  (SIGGRAPH/NeurIPS/JCP) (method + plan)
```

Every phase balances **physical/geometric rigor** with **modern machine learning & neural representation leverage** — treating **classical numerical methods, hybrid neural–classical solvers, operator learning & learned physics surrogates, neural fields / 3DGS / PINNs / inverse physics, and generative/RL physics** as equally valid first-class paradigms (never artificially banning ML, operator learning, or classical routes):

- **Governing Physics / PDE / Data Regime**: elastodynamics, hyperelasticity ($\Psi(\mathbf{F})$), frictional contact/IPC, incompressible Navier–Stokes / Euler fluids, multiphase / cloth / hair / shells, Helmholtz / Poisson / biharmonic, radiative / Walk-on-Spheres transport, inverse material/lighting/geometry estimation, or real-world multi-view / mocap / PDE datasets
- **Spatial, Field & Operator Representation**: tetrahedral/surface FEM, Eulerian MAC grid, MPM, BEM, coordinate INRs (SIREN / WIRE / Fourier features), multi-resolution HashGrids, 3D Gaussian Splatting / RBF kernels, Neural Operators (FNO / DeepONet / Geo-FNO / MeshGraphNets / Transformer operators / PDE foundation models), diffusion/flow latent dynamics, reduced-order / subspace bases
- **Time Integration, Solver Coupling & Learning**: implicit Newton–PCG / Cholesky / AMG, symplectic / variational integrators, neural preconditioners / coarse-grid correctors, amortized operator learning & autoregressive/pushforward rollouts, per-scene or generalizable neural fields / PINNs, differentiable physics & RL control
- **Physical Consistency & Evaluation**: energy/momentum/divergence behavior, $\det(\mathbf{F}) > 0$ & contact fidelity, OOD geometry/BC/parameter generalization, temporal coherence, and fair comparison against **strong paradigm-matched baselines** (strong neural/ML baselines AND/OR GPU/C++ classical solvers with transparent offline + online cost reporting)

## Constants

- **MAX_PILOT_IDEAS = 3** — Validate at most 3 top ideas via fast 1D/2D analytical, toy-3D, or small-dataset pilots
- **PILOT_MAX_HOURS = 2** — Keep pilots lightweight (1D/2D PDE/MMS test, single-tet inversion test, 2D vortex/cantilever/contact benchmark, or small-split operator/neural-field generalization test) before scaling to large 3D scenes or multi-physics pretraining
- **AUTO_PROCEED = true** — When `true`, report the strongest paradigm-coherent, well-evidenced choice and continue in the same turn
- **REVIEWER_MODEL = `gpt-6-astra`** — External reviewer model via Codex MCP
- **TARGET_VENUES = `SIGGRAPH, SIGGRAPH_ASIA, ACM_TOG, EUROGRAPHICS, SCA, SGP, JCP, CMAME, CVPR, NeurIPS, ICLR, ICML`** — Default venue lens

> Override inline, e.g. `/idea-discovery-graphics "geometry-generalizable neural operator for 3D elastodynamics" — focus venues: SIGGRAPH, NeurIPS` or `/idea-discovery-graphics "neural preconditioner for stiff cloth contact" — focus venues: SIGGRAPH, ACM_TOG` or `/idea-discovery-graphics "physics-consistent 4D Gaussian splatting from monocular video" — focus venues: CVPR, SIGGRAPH`

## Phase 0: Freeze the Graphics & Physics Problem Frame

Extract or infer this **Graphics & Physics Problem Frame** from `$ARGUMENTS`, `RESEARCH_BRIEF.md` (if present), and local project files:

- **Physical / Geometric Domain**: elastodynamics, fluid dynamics, contact/cloth/hair, geometry processing/SDF, inverse physics, neural rendering + physics, general PDE / operator learning, generative or RL physics
- **Research Paradigm Preference (unless user specifies otherwise, keep open to all)**: classical numerical, hybrid neural–classical, operator learning / learned surrogate, neural field / 3DGS / PINN / inverse physics, generative / RL physics
- **Governing Equation / Data Regime**: continuous PDE / variational energy, boundary conditions ($\Gamma_D, \Gamma_N$), and/or benchmark dataset / observation regime
- **Representation / Model Class**: mesh / grid / MPM / INR / HashGrid / 3DGS / Neural Operator (FNO / DeepONet / GNN / Transformer) / Diffusion / hybrid
- **Target Bottleneck**: ill-conditioned linear solves, CFL timestep restriction, element inversion / self-penetration, MLP spectral bias on sharp shocks/creases, OOD geometry/BC/resolution generalization, rollout error accumulation, slow inverse/many-query optimization, lack of differentiability through contact/remeshing
- **Target Baselines (Paradigm-Matched)**: strong neural/ML baselines (e.g., FNO, DeepONet, Geo-FNO, MeshGraphNets, Transolver, 3DGS, prior PINN/subspace/diffusion models) AND/OR strong classical baselines (e.g., IPC, AMG-PCG, MPM, WoS, PolyFEM, Taichi/Warp) appropriate to the claim
- **Compute & Software Stack**: Taichi, NVIDIA Warp, PyTorch, JAX, CUDA/C++, PolyFEM, Mitsuba 3, Blender/Polyscope
- **Target Venue Tier**: Graphics (`SIGGRAPH` / `ACM_TOG` / `EG` / `SCA` / `SGP`), Computational Physics (`JCP` / `CMAME` / `SISC`), or Vision/ML (`CVPR` / `NeurIPS` / `ICLR` / `ICML`)

Write this frame to working notes before Phase 1.

## Phase 1: Graphics, Computational Physics & SciML Literature Survey

Invoke `/research-lit` covering both preprints (`cs.GR`, `physics.comp-ph`, `math.NA`, `cs.CV`, `cs.LG`) and published ACM/EG/Elsevier/SIAM/ML venues:

```
/research-lit "$ARGUMENTS — focus venues: SIGGRAPH, ACM TOG, Eurographics, SCA, SGP, IEEE TVCG, JCP, CMAME, CVPR, NeurIPS, ICLR, ICML — arXiv categories: cs.GR, physics.comp-ph, math.NA, cs.LG, cs.CV" — sources: all, semantic-scholar, gemini — composed: idea-stage/IDEA_REPORT.md
```

### Build a Paradigm × Representation × Evaluation Matrix

For each key paper, classify:

| Axis | Examples |
|------|----------|
| Physics / Task | Neo-Hookean elasticity, frictional IPC, Navier–Stokes, Poisson/Helmholtz, Eikonal/SDF, 4D reconstruction, inverse material recovery |
| Paradigm | Classical solver, hybrid neural–classical, operator learning / surrogate, neural field / 3DGS / PINN, generative / RL physics |
| Representation / Backbone | Tet mesh, MAC grid, MPM, SIREN/HashGrid, 3DGS, FNO/DeepONet/MeshGraphNets/Transformer, Diffusion/Flow, WoS |
| Constraints & Stability | Hard by construction ($\det\mathbf{F}>0$, $d_{\text{pen}}=0$, $\nabla\cdot\mathbf{u}=0$, $\mathrm{SO}(3)$), soft physics loss, rollout stabilization, or data-driven |
| Regime: Per-scene vs. Amortized | Per-scene optimization, shape/parameter-conditioned, zero-shot multi-physics operator / foundation model |
| Baselines Compared | Strong neural/operator baselines and/or GPU/C++ classical baselines? |
| Bottleneck / Failure Mode | Spectral bias, autoregressive drift, OOD geometry/BC drop, stiff contact instability, training/data cost, memory scaling |

## Phase 2: Domain-Anchored Idea Generation & Filtering

Invoke `/idea-creator` with the Graphics & Physics Problem Frame:

```
/idea-creator "$ARGUMENTS — graphics/physics frame: [paste Problem Frame] — focus venues: SIGGRAPH, ACM TOG, Eurographics, JCP, NeurIPS, ICLR, CVPR — keep all legitimate paradigms open (classical, hybrid neural-classical, operator learning / learned surrogates, neural fields / 3DGS / PINNs, differentiable & generative physics); require clear mathematical/algorithmic formulation, strong paradigm-matched baselines, and a fast falsifiable pilot"
```

### Strong Graphics, Physics Simulation & Physics-ML Idea Patterns (All Welcome)

- **Operator learning, neural surrogates & physics foundation models**: FNO / DeepONet / Geo-FNO / MeshGraphNets / Transformer operators that generalize across complex 3D geometries, boundary conditions, resolutions, or multi-physics families — unlocking fast amortized many-query inference, inverse design, interactive editing, or data-driven subgrid closure.
- **Hybrid neural–classical coupling**: neural spectral/multigrid preconditioners, coarse-grid correctors, warm-starts inside Newton–PCG, or neural control variates for Walk-on-Spheres that preserve exact discrete accuracy while accelerating convergence.
- **Structure-preserving & physics-informed neural methods**: divergence-free vector potentials, symplectic/Hamiltonian integrators, $\mathrm{SO}(3)$-equivariant constitutive models, barrier-aware collision handling, or PINNs/variational fields tailored to sparse/noisy observations, unknown material discovery, or complex BCs where classical forward solves are expensive or ill-posed.
- **Expressive 3D/4D neural fields & rendering–physics coupling**: HashGrid, wavelet, 3D Gaussian Splatting, or moving-kernel/RBF representations capturing sharp creases, vortices, thin shells, fractures, and physically consistent 4D dynamics from visual observations.
- **Differentiable physics, inverse problems & generative/RL physics**: smooth or exact gradient flow through contact/remeshing/rendering, diffusion/flow-matching models for 4D physical dynamics and secondary motion, or RL/imitation control for physics-based animation.
- **Pure classical numerical & geometric advances**: novel discretizations, contact barriers, time integrators, or geometry-processing algorithms that unlock new robustness or scale cleanly.

### Genuine Pitfalls to Avoid (Methodological Quality Checks — Never Paradigm Bans)

- **Claim–baseline mismatch**: claiming speedup over classical solvers while only comparing against unoptimized single-threaded Python, OR proposing a neural operator / neural field without comparing against strong recent ML baselines (e.g., FNO, MeshGraphNets, Transolver, 3DGS).
- **Scope or metric misrepresentation**: pitching a per-scene optimizer as a zero-shot generalizable solver, reporting collocation PDE residual as true $L_2$ solution error, or hiding offline training / per-scene fitting times (per-scene optimization and offline training are completely legitimate when disclosed honestly!).
- **Unmotivated module / loss bloat**: adding extra architectural blocks or loss terms that do not demonstrably improve accuracy, stability, generalization, or visual fidelity in ablations.
- **Visual–physical disconnect**: claiming numerical precision without quantitative error/convergence/invariant numbers, OR claiming graphics quality using only blurry $L_2$ averages that erase vortices, wrinkles, or sharp contact.

## Phase 3: Fast Falsifiable Pilot Design ($\le 2$ Hours)

Before committing to heavy 3D assets or large pretraining runs, design (and when local code/GPU permits, execute) a **fast falsifiable pilot ($\le 2$ hours)** matched to the idea's paradigm:

- **Operator Learning / Learned Surrogate / Generative Physics ideas**: small 2D PDE or dynamic-scene split (e.g., 2D Navier–Stokes / elasticity / cloth benchmark) testing in-distribution accuracy, OOD geometry/BC/resolution transfer, autoregressive multi-step rollout stability, and online inference speed vs. strong neural + classical baselines.
- **Numerical PDE / Hybrid Solver ideas**: 1D Burgers/advection shock test, 2D Poisson/Helmholtz with L-shaped singularity or high-contrast coefficients, or 2D Taylor–Green / Karman vortex street — check log-log convergence, iteration count reduction, spectral error, and $5\times$ rollout stability.
- **Solid / Contact Simulation ideas**: single-tetrahedron extreme compression/inversion recovery ($\det\mathbf{F} = -1 \to +1$), 2D cantilever beam large-bending energy behavior, twisting prism, or two-body stiff impact.
- **Neural Field / 3DGS / Inverse Physics ideas**: 2D/3D SDF with sharp corners + thin plates, sparse-view material parameter recovery, or short dynamic 4D sequence checking geometry/appearance metrics and temporal flicker.

## Phase 4: Classical + Modern Novelty Check

For each surviving idea, run `/novelty-check`:

```
/novelty-check "[idea description + physical/learning formulation + architecture/representation + solver/training mechanism + modern ML & classical numerical/graphics prior-art terms]"
```

**Dual-Lens Novelty Rule**: Search **both** recent 2023–2026 ML/graphics/vision papers (SIGGRAPH, CVPR, NeurIPS, ICLR, ICML) AND **classical graphics / scientific computing terminology** (e.g., algebraic multigrid, Krylov recycling, modal/subspace dynamics, cubature, RBFs, Moving Least Squares, BEM, Walk-on-Spheres, symplectic integrators). Respect genuine ML/operator-learning advances while catching unintentional rediscovery of classical methods.

## Phase 5: External Critical Review & Refinement

Invoke `/research-review` framed as a **Senior SIGGRAPH / ACM TOG / JCP / CVPR / NeurIPS Reviewer** matched to the idea's target venue and paradigm:

```
/research-review "[top surviving idea(s) + Problem Frame + paradigm-matched neural & classical baselines + pilot results/plan — evaluate rigorously within its paradigm without anti-ML or anti-classical bias]"
```

Ask the reviewer to stress-test (applying the axes that match the idea's actual claims):
1. Against the strongest **paradigm-matched baselines** (recent neural operators / neural fields / generative models AND/OR tuned GPU/C++ classical solvers as relevant), where does this clearly win and where is the tradeoff?
2. Are physical constraints, generalization assumptions (per-scene vs. amortized OOD), and cost accounting (offline training / fit time vs. online latency) scoped honestly and cleanly?
3. What stress test (wild geometry, OOD parameters/BCs, high stiffness/$\mathrm{Re}$, or long rollout horizon) would most convincingly test the core claim?
4. What flagship visual + quantitative demo (Teaser + Supplemental Video / benchmark figure) would make a senior reviewer champion this paper?

Then pass the top validated idea into `/research-refine-pipeline` to produce `refine-logs/FINAL_PROPOSAL.md` and `refine-logs/EXPERIMENT_PLAN.md`, and compile `idea-stage/IDEA_REPORT.md`.
