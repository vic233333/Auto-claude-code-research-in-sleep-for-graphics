# Graphics, Physics Simulation & Neural Numerical Methods Protocol

> Canonical domain reference for ARIS projects in **Computer Graphics**, **Physics-Based Simulation**, **Neural Fields & Differentiable Physics**, and **Neural Numerical Methods (PDE Solvers / Neural Operators / Hybrid Solvers)**.

## 1. Governing Physics Before Discretization or Neural Parameterization

Every technical proposal, derivation, and method section must cleanly separate **three layers**:

1. **Continuous physical / mathematical formulation**:
   - Domain $\Omega \subset \mathbb{R}^d$, boundary $\partial \Omega = \Gamma_D \cup \Gamma_N$, time horizon $[0, T]$.
   - Governing PDE, conservation law, or variational principle (e.g., hyperelastic potential $\Psi(\mathbf{F})$, action integral, incompressible Navier–Stokes, Helmholtz/Poisson, radiative transfer).
   - Physical parameters with explicit units or nondimensional numbers (Young's modulus $E$, Poisson's ratio $\nu$, density $\rho$, Reynolds number $\mathrm{Re}$, Courant number $\mathrm{CFL}$).
2. **Spatial & field representation**:
   - Classical discretizations: FEM (linear/high-order tet/hex/shell), Eulerian MAC grid, MPM (particles + background grid), BEM / boundary integral, Walk-on-Spheres (WoS), spectral / B-spline bases.
   - Neural representations: coordinate MLPs (SIREN, WIRE, Fourier features), multi-resolution HashGrids (Instant-NGP), explicit/hybrid primitives (3D Gaussian Splatting, neural RBFs, octrees), or function-space Neural Operators (FNO, DeepONet, Geo-FNO, GNN/MeshGraphNets, Transformer operators).
3. **Time integration, solver coupling, or optimization**:
   - Explicit vs. implicit time stepping (symplectic Euler, Newmark, BDF2, incremental potential / IPC), Newton–PCG / multigrid / Cholesky, neural warm-starting, neural preconditioning, per-scene PINN/variational optimization, or autoregressive/all-at-once rollout.

**Anti-pattern**: Never mix continuous differential operators and discrete neural loss terms in the same equation without specifying quadrature, sampling measure, and boundary condition enforcement (hard ansatz vs. Nitsche/penalty).

---

## 2. Structural & Physical Invariants Checklist

Reviewers at SIGGRAPH / ACM TOG / Eurographics / JCP / CMAME / NeurIPS will immediately probe whether a neural or hybrid solver respects fundamental physical invariants:

| Invariant / Property | What to check and report |
|---|---|
| **Conservation / Dissipation** | Total energy $E(t)$ trajectory (exact conservation for Hamiltonian systems, monotone numerical dissipation for implicit schemes; flag artificial energy injection / blow-up), linear momentum $\mathbf{p}(t)$, angular momentum $\mathbf{L}(t)$, mass/volume conservation. |
| **Frame Indifference / Symmetries** | Objectivity under rigid motion ($\Psi(\mathbf{R}\mathbf{F}) = \Psi(\mathbf{F})$ for $\mathbf{R} \in \mathrm{SO}(3)$), Galilean / $\mathrm{SE}(3)$ equivariance or invariance. |
| **Geometric Validity** | Orientation preservation ($\det(\mathbf{F}) > 0$ — zero inverted elements), intersection-free / penetration-free contact ($d_{\text{pen}} = 0$ via barrier/IPC or exact CCD), Eikonal fidelity ($\|\|\nabla \phi\| - 1\|$) for SDFs. |
| **Incompressibility / Elliptic Constraints** | Divergence-free residual $\|\nabla \cdot \mathbf{u}\|_{L^2 / L^\infty}$ (streamfunction/curl parameterization $\mathbf{u} = \nabla \times \boldsymbol{\psi}$ or pressure projection vs. soft penalty). |
| **Consistency & Convergence** | Does error vanish at a predictable rate $O(h^p + \Delta t^q)$ under resolution refinement, or saturate early due to MLP spectral bias / quadrature noise? |
| **Long-Horizon Rollout Stability** | Evaluate at $2\times$–$10\times$ the training horizon $T_{\text{train}}$ and across varied $\Delta t$ / CFL regimes. |

---

## 3. Fair Classical Baselines & Accuracy–Runtime Pareto Discipline

A neural numerical method or neural simulation paper stands or falls on **honest comparison against classical numerical solvers**:

1. **No strawman classical baselines**:
   - Never compare a GPU-accelerated PyTorch / Warp / Taichi / CUDA neural method against a single-threaded Python/NumPy loop and claim "$1000\times$ speedup".
   - Compare against **strong, idiomatic baselines** on matched hardware (or explicitly label CPU vs. GPU with thread counts and SIMD/BLAS backend): e.g., Taichi / NVIDIA Warp GPU solvers, AMGCL / cuSPARSE PCG, SuiteSparse CHOLMOD, PolyFEM, IPC Toolkit, FEniCSx, JAX-CFD, Mitsuba 3.
2. **Accuracy–Runtime Pareto frontier (never runtime alone)**:
   - Speedup without matched accuracy is meaningless (a coarse 16³ classical grid is also "100× faster").
   - Plot **Error ($L_2$ / $H^1$ / Chamfer / Energy drift) vs. Wall-Clock Time (ms/step or total solve time)** by sweeping classical grid/mesh resolution and solver tolerance alongside the neural/hybrid method.
3. **Full cost accounting (offline + warmup + online)**:
   - Always separate and report:
     - $T_{\text{data}}$: dataset generation time (how many classical solves were required?),
     - $T_{\text{train}}$: offline training GPU-hours,
     - $T_{\text{fit}}$: per-scene / per-geometry optimization or precomputation time,
     - $t_{\text{step}}$: online per-timestep / per-query wall-clock latency (with `torch.cuda.synchronize()` / kernel sync after warmup),
     - Peak GPU VRAM and total Degrees of Freedom (DoFs / particles / vertices / network parameters),
     - **Break-even count** $N_{\text{break-even}}$ when amortizing training or precomputation cost.
4. **No Inverse Crime**:
   - Reference ground truth for PDE / forward / inverse problems must be computed at **substantially higher spatial/temporal resolution** (e.g., $4\times$ finer mesh/grid, higher-order elements, or analytical / manufactured solution) or with an independent reference solver — never on the exact same coarse discretization or ansatz space being evaluated.

---

## 4. Visual, Geometric & Temporal Evaluation Standards

Numbers alone cannot validate a Computer Graphics or Physics Simulation paper:

- **Synchronized visual comparisons**: Render all methods with **identical camera intrinsics/extrinsics, lighting, materials, and frame timestamps**. Never apply post-hoc mesh smoothing, denoising, or favorable shaders only to "Ours".
- **Expose internal structure**: Include **wireframe overlays**, **cross-sectional slices**, **vorticity / stress / pointwise error colormaps** (use perceptually uniform colormaps such as `viridis`, `inferno`, `magma`, or diverging `coolwarm` with a **shared colorbar scale** across all methods — never uncalibrated per-method colorbars or `jet`).
- **Temporal coherence**: Static screenshots hide high-frequency flickering, popping in frame-by-frame neural fields, contact jitter, and late-stage blow-up. Always evaluate multi-frame temporal metrics (frame-to-frame difference, energy trace, surface normal consistency) and prepare synchronized side-by-side sequences for `/supplemental-video`.
