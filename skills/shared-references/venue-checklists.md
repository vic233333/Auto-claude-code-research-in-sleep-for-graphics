# Venue Checklists for SIGGRAPH / ACM TOG, Eurographics, JCP / CMAME, CVPR, NeurIPS, ICLR, ICML, and IEEE

Use this reference near the end of `paper-plan` and during the final checks in `paper-write`.

## When to Read

- Read once when setting the target venue.
- Read again before locking the outline.
- Read again during final submission-readiness checks.

## Universal Requirements (Graphics, Simulation & AI4Science)

Across graphics, computational physics, and ML venues, the following are expected:

- strict double-blind anonymization (except single-blind journals such as JCP/CMAME/IEEE Transactions — check CFP),
- clear separation of continuous physics/PDEs, spatial/neural representation, and discrete solver/optimization,
- full runtime & hardware disclosure table (DoFs / grid / particle / parameter counts, GPU/CPU model, precision `fp32`/`fp64`, offline training + per-scene warmup + per-step wall-clock time, peak VRAM),
- honest limitations (failure regimes, extreme stiffness/deformation, topology or boundary-condition limits),
- clear mapping from claims to quantitative + visual/temporal evidence.

## ACM SIGGRAPH / SIGGRAPH Asia & ACM TOG

Planning implications:

- **Two tracks at SIGGRAPH / SIGGRAPH Asia**:
  - **Journal track (ACM TOG)**: `\documentclass[acmtog,anonymous,review]{acmart}` with `\citestyle{acmauthoryear}`. Typically ~10–14 pages of main technical content (excluding references; verify current CFP length-equivalence rules).
  - **Conference track**: `\documentclass[sigconf,anonymous,review]{acmart}` with `\citestyle{acmauthoryear}`. Strict page limit (typically 8–9 content pages + references-only pages; verify current CFP).
- **Page-1 Teaser Figure (`\begin{teaserfigure}`) is virtually mandatory**: placed before `\maketitle`, showcasing the flagship simulation/neural-field capability, complex geometry/physics, and key visual/quantitative takeaway at a glance.
- **Representative Image**: prepare a clean high-res representative image (with no embedded author metadata) required by the submission portal.
- **Supplemental Video is critical**: for physics simulation, dynamic neural fields, and interactive/iterative solvers, reviewers rely heavily on the 3–5 minute MP4 supplemental video (see `/supplemental-video`) to judge temporal stability, contact/collision fidelity, flickering, and real-time speed.
- **Performance & Discretization Table**: every major figure/example in a SIGGRAPH/TOG simulation paper must have a corresponding row in a statistics table listing scene name, DoFs / vertices / tets / particles / network params, $\Delta t$, substeps, linear/Newton iterations, memory, precomputation/training time, and ms/frame.

Final-check implications:

- Verify `\citestyle{acmauthoryear}` and `\bibliographystyle{ACM-Reference-Format}` (or `acm`) — SIGGRAPH/TOG uses author–year citations `(Author et al. 2025)`, NOT numeric `[1]`.
- Confirm `\begin{CCSXML}` and `\ccsdesc{Computing methodologies~Physical simulation}` (or appropriate CCS concepts) and `\keywords{...}` are populated.
- Strip author/institution metadata from PDF (`exiftool` / `pdfinfo`) AND from supplemental video container metadata and voiceover/title cards!
- Check all error heatmaps use a shared colorbar range across compared methods.

## Eurographics (EG) / CGF / SCA / SGP / Pacific Graphics

Planning implications:

- Published in *Computer Graphics Forum (CGF)* (or ACM proceedings for some SCA tracks — verify current year CFP).
- Typically two-column format (`egpubl.cls`), 9–10 pages main body + references.
- **SCA (Symposium on Computer Animation)**: strong emphasis on time-integration stability, large timesteps, contact/friction, fluid/cloth/hair/elastodynamics dynamics, and supplemental video rollouts.
- **SGP (Symposium on Geometry Processing)**: strong emphasis on discrete differential geometry, exactness on meshes/point clouds/SDFs, robustness on Thingi10K / wild meshes (non-manifold, slivers, open boundaries), and mathematical rigor.

Final-check implications:

- Confirm double-blind compliance (anonymized Submission ID in header/macro).
- Verify mesh/geometry robustness stress tests (e.g., Thingi10K or noisy scans) if claiming geometric generality.
- Ensure supplemental video timestamps match scenarios discussed in the text.

## JCP / CMAME / SIAM SISC (Computational Physics & Numerical PDEs)

Planning implications:

- Typically **single-blind** journal format (`elsarticle` for JCP/CMAME, `siamart` for SISC) — verify journal guide.
- **Method of Manufactured Solutions (MMS) & Convergence Order Tables are expected**: show spatial $h$-refinement and temporal $\Delta t$-refinement log-log slopes ($L_2$, $L_\infty$, $H^1$ errors) before complex 3D engineering benchmarks.
- **Conservation & Stability Analysis**: include discrete energy / momentum / divergence-free trajectories over long horizons and conditioning / spectral radius / CFL analysis.
- **Fair Classical Baselines**: compare Neural Operators / PINNs / hybrid solvers against well-tuned FEM / FVM / DG / Spectral / Multigrid solvers at matched precision (`fp64` when machine-precision convergence is studied; explain `fp32` saturation explicitly if using single precision).

Final-check implications:

- Verify zero "inverse crime" (reference solutions computed on substantially finer grids/orders or analytical solutions).
- Report exact solver tolerances (`rtol`, `atol`), quadrature rules, boundary condition enforcement, and offline training + data generation costs alongside inference times.

## CVPR / ICCV / ECCV / 3DV (3D Vision, Neural Fields & Differentiable Physics)

Planning implications:

- Strict 8-page main body limit (two-column `cvpr`/`iccv`/`eccv` style), references excluded.
- Strong visual comparison grids with zoomed-in crop boxes highlighting thin structures, sharp geometry, specular reflections, and contact boundaries.
- Quantitative metrics must pair appearance (PSNR, SSIM, LPIPS) with geometry (Chamfer Distance, F-score, normal consistency, Eikonal error) and physical plausibility (penetration, trajectory error) where applicable.

Final-check implications:

- Confirm anonymous Paper ID is set in the style macro (`\def\cvprPaperID{...}`).
- Ensure per-scene optimization time, training memory, and rendering/simulation FPS are reported in the main comparison table.

## NeurIPS / ICML / ICLR (Neural PDEs, Neural Operators, Differentiable Simulation & ML)

Planning implications:

- Main body limit: NeurIPS = 9 pages, ICLR = 9 pages, ICML = 8 pages (references and appendices outside main page budget).
- For Neural PDE / Physics-ML submissions: ML reviewers expect multi-seed statistical reporting AND evaluation on standard PDE/physics benchmarks (e.g., PDEBench, Navier–Stokes, Darcy, Elasticity, MeshGraphNets benchmarks, DiffTaichi/Warp tasks) alongside OOD generalization (unseen Reynolds numbers, boundary conditions, or geometries).
- NeurIPS requires the mandatory Paper Checklist; ICML requires the Broader Impact statement; ICLR strongly values front-loaded clarity and reproducibility statements.

Final-check implications:

- Confirm venue-required checklists / impact statements are complete.
- Verify theory theorems state explicit regularity / Sobolev / Lipschitz assumptions and include complete proofs in the appendix.
- Confirm strict double-blind anonymization (no GitHub usernames, server hostnames, or grant numbers).

## IEEE Journal & Conference (IEEE TVCG, TPAMI, ICRA, etc.)

Planning implications:

- **IEEE TVCG** (Visualization & Computer Graphics): uses `IEEEtran` (`[journal]` or VGTC journal template depending on track — check whether regular TVCG submission or IEEE VR/VIS track, as VR/VIS tracks are double-blind while regular TVCG is single-blind).
- Use `\cite{}` (numeric citations via `cite` package, `IEEEtran.bst`). Do NOT mix `natbib` `\citep`/`\citet`.
- References **count toward the page limit** in IEEE journals/conferences (TVCG regular papers typically 12 pages + up to 2–4 paid overlength pages).

Final-check implications:

- Verify no `\citep` or `\citet` commands exist; check `\bibliographystyle{IEEEtran}`.
- Check 300+ DPI figures and `\begin{IEEEkeywords}` block.

## Minimal Submission Checklist

Before submission, verify:

- the venue-specific document class, citation style (`acmauthoryear` vs `natbib` vs numeric `\cite`), and page budget are satisfied,
- Page-1 teaser figure (for graphics/vision venues) and performance/discretization breakdown table are complete,
- classical vs. neural baselines are compared fairly on accuracy–runtime Pareto (with training/warmup costs disclosed),
- citations, figures, colormaps, equations, and supplemental video references are internally consistent,
- the PDF (and supplemental video, if double-blind) is fully anonymized.
