---
name: supplemental-video
description: "Plan, render, compose, and audit a submission-ready Supplemental Video (MP4) for Computer Graphics, Physics Simulation, Neural Fields, and Vision venues (SIGGRAPH / SIGGRAPH Asia / ACM TOG / Eurographics / SCA / CVPR). Covers timestamped storyboard, headless rendering (Mitsuba 3 / Blender / Polyscope / PyVista / Matplotlib), synchronized split-screen FFmpeg composition, double-blind metadata scrubbing, and reviewer audit. Use when user says \"做补充视频\", \"supplemental video\", \"SIGGRAPH demo video\", \"仿真对比视频\", \"render paper video\", or prepares visual rollouts for submission."
argument-hint: "[paper-dir-or-renders-dir] [— venue: SIGGRAPH, duration: 240s]"
allowed-tools: Bash(*), Read, Write, Edit, Grep, Glob, mcp__codex__codex, mcp__codex__codex-reply, mcp__manual_review__review, mcp__manual_review__review_reply, mcp__antigravity__antigravity, mcp__antigravity__antigravity-reply, mcp__grok__grok, mcp__grok__grok-reply, mcp__claude-review__review, mcp__claude-review__review_reply, mcp__claude-review__review_start, mcp__claude-review__review_reply_start, mcp__claude-review__review_status
---

# Supplemental Video: SIGGRAPH / TOG / CVPR Demo & Rollout Pipeline

> **Before each reviewer slot**, follow [Selectable Reviewers](../shared-references/reviewer-backends.md):
> resolve invocation → `.aris/reviewer.json` → Claude Code default (Codex MCP)
> with `reviewer_route.py` through the canonical helper resolver, preserving this
> slot's tier, fresh contexts, source/image inputs and deterministic gates.
> Codex examples/pins below apply only to `backend=codex`; other routes use their
> own first-call/reply contract. Save the route and actual returned identity;
> unavailable selections are `REVIEW_UNAVAILABLE`. Classify acceptance from actual
> families/completion/scope. Forward invocation reviewer/model/effort overrides
> to reviewer-bearing children. Generation workers are unchanged.

Build a submission-ready supplemental video for: **$ARGUMENTS**

## Why This Skill Exists

In Computer Graphics (`SIGGRAPH`, `SIGGRAPH Asia`, `ACM TOG`, `Eurographics`, `SCA`) and 3D Vision / Physics Simulation (`CVPR`, `ICCV`, `ECCV`, `NeurIPS`), **reviewers watch the 3–5 minute supplemental video before or immediately after reading the abstract**. Static paper figures cannot prove:
- **Temporal stability** (absence of high-frequency neural-field flickering, popping, or late-horizon solver blow-up),
- **Physical plausibility** (momentum conservation, crisp vortices, realistic secondary motion, zero contact tunneling/jitter),
- **True interactive / real-time wall-clock speed** (`1× real-time` capture vs. offline rendering).

## Constants

- **VENUE = `SIGGRAPH`** — Default venue (`SIGGRAPH`, `ACM_TOG`, `EUROGRAPHICS`, `SCA`, `CVPR`, `NeurIPS`).
- **TARGET_DURATION_SEC = 240** — Typical 4-minute target (SIGGRAPH usually caps around 5:00; CVPR often 3:00–5:00 — verify current CFP).
- **RESOLUTION = `1920x1080`** — 1080p (`30` or `60` fps), `yuv420p` H.264 MP4 for universal reviewer playback.
- **MAX_SIZE_MB = 100** — Conservative portal upload cap (adjust to CFP limit, e.g. 100–200 MB).
- **ANONYMOUS = true** — Strip all author/institution/machine metadata, watermarks, desktop usernames, and identifying voice accents (prefer clean burned-in captions or neutral TTS when double-blind).
- **OUTPUT_DIR = `supplemental_video/`**
- **REVIEWER_MODEL = `gpt-6-astra`**

## Workflow

### Phase 1: Storyboard & Timing Budget (`supplemental_video/STORYBOARD.md`)

Read `paper/main.tex` (or `NARRATIVE_REPORT.md`) and inventory available simulation caches (`.ply`, `.obj`, `.vdb`, `.npz`, `.vtk`) and rendered frame sequences. Design a timestamped storyboard:

| Segment | Time | Visual Content | Mandatory Overlay / Label |
|---------|:----:|----------------|---------------------------|
| **1. Cold-Open Teaser** | `0:00–0:25` | Flagship 3D simulation / neural-field result in motion (no slow title-card stall > 3s!) | Scene DoFs, ms/frame (or speedup vs. baseline), Paper ID |
| **2. Problem & Prior Failure** | `0:25–0:55` | Synchronized split-screen showing *why* classical / prior neural baseline fails (blow-up, spectral smoothing, element inversion, 100× slower) | Exact $\Delta t$, resolution, hardware, playback speed (`1×` vs `0.25× slow-mo`) |
| **3. Core Method Intuition** | `0:55–1:35` | Clean visual diagram / animated 1D-2D PDE / representation breakdown (continuous → discrete/neural → solver step) | Minimal equations matching paper notation verbatim |
| **4. Main Benchmark Comparisons** | `1:35–2:55` | Synchronized 2-up / 4-up grid (Ground Truth / Classical Ref, Prior SOTA, Ours) with identical camera, lighting, and shared colorbar | Playback rate badge (`1× sim time`), error / FPS readout |
| **5. Stress Tests & Generalization** | `2:55–3:35` | Extreme stiffness, wild geometry, OOD boundary conditions, $5\times$–$10\times$ long-horizon rollout + live energy/invariant plot | Cutaway / wireframe / $\det(\mathbf{F})$ or error inset |
| **6. Ablations & Honest Limitations** | `3:35–4:00` | Component removal effect + one honest failure case (where method breaks) | Brief takeaway caption |

### Phase 2: Headless Rendering & Visual Parity Rules

When generating or re-rendering sequences (via Blender Python `bpy`, Mitsuba 3 `mitsuba`, Polyscope headless, PyVista/VTK, or Matplotlib):

1. **Strict Visual Parity**: Lock camera extrinsics/intrinsics, environment map / area lights, material roughness/albedo, and frame numbers across *every* compared method.
2. **Explicit Speed Badges**: Every dynamic clip MUST carry a corner badge stating playback basis: e.g., `Playback: 30 fps (0.5× physical time) | Sim: 4.2 ms/frame on RTX 4090` or `Live 1× Real-Time Capture`. Never pass off offline frame-by-frame renders as "real-time" without disclosing render + sim time separately!
3. **Shared Colorbars**: Any scalar field (error $\|u - u^\star\|$, vorticity $|\nabla \times \mathbf{u}|$, Von Mises stress, SDF Eikonal error) must lock `[vmin, vmax]` across all panels in a comparison shot.

### Phase 3: FFmpeg Assembly, Encoding & Anonymity Gate

Assemble shots reproducibly via a Python/shell script `supplemental_video/build_video.py` (or `.sh`) using `ffmpeg`:

```bash
# Submission-safe H.264 MP4 (plays natively in Chrome, Safari, QuickTime, VLC, Windows)
ffmpeg -y -i raw_assembled.mp4 \
  -map_metadata -1 \
  -c:v libx264 -pix_fmt yuv420p -profile:v high -level 4.2 \
  -crf 18 -preset slow -r 30 \
  -movflags +faststart \
  supplemental_video/submission_supplemental.mp4
```

Run deterministic submission preflight checks:
1. `ffprobe` verifies codec (`h264`), pixel format (`yuv420p`), resolution (`1920x1080`), duration $\le$ venue cap, and file size $\le$ `MAX_SIZE_MB`.
2. `ffprobe -show_format` confirms zero leaked metadata tags (`artist`, `comment`, `encoder` paths, user home directory).
3. Extract 1 keyframe every 5 seconds into `supplemental_video/contact_sheet/` and inspect visually for cropped labels, unreadable font sizes, black frames, or visual desynchronization between split-screen panels.

### Phase 4: Cross-Model Storyboard & Claim Consistency Audit

Run a fresh reviewer check comparing `STORYBOARD.md` + extracted contact-sheet frames + `paper/main.tex`:

```
mcp__codex__codex:
  model: gpt-6-astra
  config: {"model_reasoning_effort": "xhigh"}
  sandbox: read-only
  cwd: [project directory]
  prompt: |
    Audit this Computer Graphics / Physics Simulation supplemental video package for SIGGRAPH / TOG / CVPR submission readiness.
    Inspect:
    - Storyboard & script: supplemental_video/STORYBOARD.md
    - Assembly script: supplemental_video/build_video.py
    - Extracted keyframes: supplemental_video/contact_sheet/
    - Paper draft: paper/main.tex (if present)

    Check:
    1. Every speedup, DoF count, and metric badge in the video matches the paper's raw tables exactly.
    2. Playback speed (real-time vs offline render) and shared colorbar ranges are disclosed honestly on screen.
    3. Double-blind safety: no author names, lab logos, local filesystem paths, or terminal hostnames visible in any frame or metadata.
    4. Pacing: does the first 25 seconds immediately show the strongest visual/physical result? Are failure modes / limitations shown honestly?
```

Save reviewer trace per [`../shared-references/review-tracing.md`](../shared-references/review-tracing.md) and output `supplemental_video/VIDEO_AUDIT_REPORT.md`.
