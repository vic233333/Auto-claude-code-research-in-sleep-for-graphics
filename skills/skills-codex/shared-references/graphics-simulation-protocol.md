# Graphics, Physics Simulation & Neural Numerical Methods Protocol

> Canonical domain reference for ARIS projects in **Computer Graphics**, **Physics-Based Simulation**, **Neural Fields & Differentiable Physics**, **Operator Learning & Physics-ML Surrogates**, and **Neural Numerical Methods**.

## 0. Supported Research Paradigms (All First-Class)

Graphics and physics-AI research spans multiple equally legitimate paradigms. **Never artificially ban or reflexively reject ML, operator learning, data-driven surrogates, PINNs, soft physics losses, generative models, or per-scene neural fields — and never force classical-solver-only criteria onto a learning-first paper (or vice versa).** Match rigor, metrics, and baselines to the paradigm and claims:

| Paradigm | Representative Methods | Primary Value Proposition | Primary Baselines |
|---|---|---|---|
| **Classical Numerical & Geometric** | FEM, MPM, IPC, BEM, Walk-on-Spheres, symplectic/variational integrators, DDG | Exact convergence, physical invariants, robustness on wild geometry, raw GPU/C++ throughput | Strong GPU/C++ classical solvers (Taichi, Warp, PolyFEM, IPC, AMGCL, CHOLMOD) |
| **Hybrid Neural–Classical** | Neural preconditioners, coarse-grid correctors, warm-starts, neural control variates, subspace INRs | Preserves discrete solver tolerance / invariants while accelerating iteration or reducing DoFs | Tuned GPU/C++ classical solver + prior hybrid/neural preconditioners |
| **Operator Learning & Learned Surrogates** | FNO, DeepONet, Geo-FNO, MeshGraphNets, Transolver, PDE foundation models, learned subgrid/cloth/fluid surrogates | Amortized many-query inference across geometries/BCs/parameters, inverse design, interactive speed, or learning unresolved/unknown physics from data | Strong neural operator / GNN / Transformer baselines (+ classical solver at matched accuracy/query budget when speedup is claimed) |
| **Neural Fields, 3DGS & Inverse Physics** | NeRF, 3DGS, SIREN/WIRE/HashGrid, neural SDFs, PINNs / variational fields for sparse/noisy observations & differentiable physics | High-fidelity 3D/4D reconstruction, inverse material/geometry/BC recovery, differentiable rendering–physics coupling, per-scene or generalizable representation | Prior neural fields / 3DGS / PINN / differentiable-physics baselines (+ classical inverse/adjoint methods where applicable) |
| **Generative & Control-Based Physics** | Diffusion / flow-matching for 4D dynamics & physical motion, RL / imitation physics-based character & soft-body control | Controllability, multi-modal motion synthesis, real-video-to-physics priors, interactive physical realism | SOTA generative / RL / motion-synthesis baselines (+ physical plausibility & temporal metrics) |

---

## 1. Clear Formulation: Separate Physics, Representation, and Solver / Learning

Whether a paper is classical, hybrid, operator-learning, neural-field, or generative, its method section should clearly distinguish **three layers** so equations, discretizations, and learning objectives remain unambiguous:

1. **Physical / Geometric Problem & Data Regime**:
   - Domain $\Omega \subset \mathbb{R}^d$, boundary $\partial \Omega = \Gamma_D \cup \Gamma_N$, time horizon $[0, T]$, and whether the task is forward simulation, amortized operator mapping $\mathcal{G}: a \mapsto u$, inverse parameter/geometry recovery, or generative synthesis.
   - Governing PDE, conservation law, variational principle (e.g., hyperelastic potential $\Psi(\mathbf{F})$, incompressible Navier–Stokes, Helmholtz/Poisson, radiative transfer), or observed trajectory/multi-view dataset distribution.
   - Physical parameters with explicit units or nondimensional numbers ($E, \nu, \rho, \mathrm{Re}, \mathrm{CFL}$) and clear data/observation assumptions (clean vs. sparse/noisy, known vs. unknown physics).
2. **Spatial, Field, or Operator Representation**:
   - Classical discretizations: FEM (tet/hex/shell), Eulerian MAC grid, MPM, BEM, Walk-on-Spheres (WoS), spectral / B-spline bases.
   - Neural / ML representations: coordinate MLPs (SIREN, WIRE, Fourier features), multi-resolution HashGrids, explicit/hybrid primitives (3DGS, neural RBFs), function-space Neural Operators (FNO, DeepONet, Geo-FNO, MeshGraphNets, Transformer operators), latent dynamics / diffusion / RL policies.
3. **Time Integration, Solver Coupling, or Training / Inference Protocol**:
   - Classical / hybrid: explicit vs. implicit time stepping (symplectic Euler, Newmark, BDF2, IPC), Newton–PCG / multigrid / Cholesky, neural warm-starts or preconditioners.
   - Learning-based / neural fields: supervised data loss, physics-informed / variational PDE loss, pushforward / multi-step rollout training, test-time / per-scene optimization, or diffusion/RL sampling.

**Clarity guideline**: Combining data losses and physics/PDE penalties is standard and completely valid — just state the quadrature/sampling measure, normalization, and whether boundary conditions or invariants are enforced **by construction (hard)** or **via loss/regularization (soft)**, and measure actual violation rather than assuming exactness.

---

## 2. Structural & Physical Invariants Checklist (Proportional to Claims)

Check and report the physical properties relevant to the paper's domain and claims:

| Invariant / Property | What to check and report |
|---|---|
| **Conservation / Dissipation** | Total energy $E(t)$ trajectory (exact conservation when claiming Hamiltonian/symplectic behavior; monotone dissipation for implicit schemes; measured drift/stability for learned surrogates), linear/angular momentum, mass/volume. |
| **Frame Indifference / Symmetries** | Objectivity under rigid motion ($\Psi(\mathbf{R}\mathbf{F}) = \Psi(\mathbf{F})$ for $\mathbf{R} \in \mathrm{SO}(3)$), Galilean / $\mathrm{SE}(3)$ equivariance or invariance when relevant. |
| **Geometric Validity** | Orientation preservation ($\det(\mathbf{F}) > 0$ — element inversion counts), contact penetration depth ($d_{\text{pen}}$), Eikonal fidelity ($\|\|\nabla \phi\| - 1\|$) or normal consistency for SDFs/meshes. |
| **Incompressibility / PDE Constraints** | Divergence-free residual $\|\nabla \cdot \mathbf{u}\|_{L^2 / L^\infty}$ or PDE residual alongside **true solution error** $\|u - u^\star\|_{L^2}$ (never report collocation residual as solution error). |
| **Consistency, Convergence & Resolution Transfer** | For numerical discretizations/solvers: $h$- and $\Delta t$-refinement convergence order $O(h^p + \Delta t^q)$. For neural operators & learned surrogates: zero-shot super-resolution / discretization invariance and OOD geometry/BC/parameter generalization. |
| **Long-Horizon Rollout Stability** | Evaluate beyond training horizon (e.g., $2\times$–$5\times T_{\text{train}}$) or across varied $\Delta t$ / CFL / stiffness regimes, reporting failure onset honestly if divergence occurs. |

---

## 3. Fair Baselines (Neural & Classical) & Honest Cost Accounting

Good benchmarking compares against the **strongest baselines for the claimed capability** without distorting hardware, precision, or cost:

1. **Strong paradigm-matched baselines (no strawmen)**:
   - For **operator learning, neural fields, PINNs, differentiable physics, and generative physics**: always compare against strong recent **neural/ML baselines** (e.g., FNO, DeepONet, Geo-FNO, MeshGraphNets, Transolver, U-Net/DiT, Instant-NGP/3DGS, prior PINN/subspace models) under matched parameter/data/compute budgets.
   - Whenever **forward solver speedup or numerical accuracy vs. classical simulation** is claimed, also compare against **strong, idiomatic classical baselines** on matched hardware (or explicitly label CPU vs. GPU with thread counts and SIMD/BLAS backend): e.g., Taichi / NVIDIA Warp GPU solvers, AMGCL / cuSPARSE PCG, SuiteSparse CHOLMOD, PolyFEM, IPC Toolkit, FEniCSx, JAX-CFD, Mitsuba 3 — never claim "$1000\times$ speedup" solely against an unoptimized single-threaded Python loop.
2. **Accuracy–Runtime–Generalization Pareto (never runtime alone)**:
   - Report error/quality (`L2`, `H1`, Chamfer, PSNR/LPIPS, energy/rollout error) alongside synchronized wall-clock latency (`ms/step` or `FPS`, with `torch.cuda.synchronize()` / `ti.sync()` / `wp.synchronize()` after warm-up).
   - For solver-speedup claims, sweep classical resolution/tolerance alongside the proposed method to show the true Accuracy–Runtime Pareto curve.
3. **Transparent cost accounting (offline training & per-scene optimization are valid!)**:
   - Offline training ($T_{\text{data}}, T_{\text{train}}$) is expected and fully justified in operator learning, foundation physics models, and amortized many-query/interactive/inverse-design workloads. Per-scene optimization ($T_{\text{fit}}$) is standard in NeRF/3DGS/neural fields/PINNs.
   - Simply **disclose each cost separately** rather than hiding it:
     - $T_{\text{data}}$: dataset generation cost (if applicable),
     - $T_{\text{train}}$: offline training GPU-hours (if applicable),
     - $T_{\text{fit}}$: per-scene optimization / precomputation time (if applicable),
     - $t_{\text{step}}$: online per-step / per-query inference latency,
     - Peak GPU VRAM and DoFs / vertices / particles / network parameters,
     - **Break-even / amortization context** ($N_{\text{break-even}}$ or many-query scenario) when comparing a trained surrogate against a zero-training classical solver.
4. **No Inverse Crime**:
   - Reference ground truth for PDE / forward / inverse benchmarks must come from analytical / manufactured solutions, real physical/capture measurements, standard published datasets, or a substantially higher-resolution ($\ge 4\times$ finer) / independent reference solver — never from the exact same coarse discretization being evaluated.

---

## 4. Visual, Geometric & Temporal Evaluation Standards

For graphics, 3D/4D neural fields, and physics simulation papers, quantitative tables and visual/temporal evidence reinforce each other:

- **Synchronized visual comparisons**: Render all compared methods with **identical camera intrinsics/extrinsics, lighting, materials, and frame timestamps**. Never apply post-hoc mesh smoothing, denoising, or favorable shaders only to "Ours".
- **Expose internal structure**: Include **wireframe overlays**, **cross-sectional slices**, and **vorticity / stress / pointwise error colormaps** (use perceptually uniform colormaps such as `viridis`, `inferno`, `magma`, or diverging `coolwarm` with a **shared colorbar scale** across all methods — never uncalibrated per-method colorbars or `jet`).
- **Temporal coherence**: Static screenshots hide flickering, popping in frame-by-frame neural fields, contact jitter, and late-stage rollout drift. Evaluate multi-frame temporal metrics alongside visual sequences and prepare synchronized side-by-side rollouts via `/supplemental-video`.
