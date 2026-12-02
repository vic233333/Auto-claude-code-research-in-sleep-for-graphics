---
name: analyze-results
description: Analyze simulation, neural-field, numerical-PDE, and ML experiment results — compute convergence orders, Accuracy-vs-Runtime Pareto frontiers, physical invariant drift, multi-seed statistics, comparison tables, and insights. Use when user says "analyze results", "compare", "算收敛阶", "分析实验数据", or needs to interpret experimental data.
argument-hint: "[results-path-or-description]"
allowed-tools: Bash(*), Read, Grep, Glob, Write, Edit
---

# Analyze Experiment Results

Analyze: $ARGUMENTS

## Workflow

### Step 1: Locate Results
Find all relevant JSON/CSV result files:
- Check `figures/`, `results/`, or project-specific output directories
- Parse JSON results into structured data

### Step 2: Read the measurements in context
Identify the metric, units and run conditions. For comparisons, align the dataset and settings and show both values. Report a difference in the metric’s units (percentage points for rates). Use relative change when the baseline and metric make the ratio meaningful.

### Step 3: Numerical, Physical & Statistical Analysis
- **Refinement & convergence sweeps**: compute empirical log-log convergence order $p = \log(e_1/e_2)/\log(h_1/h_2)$ (or invoke `/solver-benchmark`'s `solver_metrics.py`) and flag precision/spectral-bias saturation
- **Accuracy–Runtime–Memory Pareto**: align hardware & precision (`fp32`/`fp64`), compare wall-clock `ms/step` at matched error (and error at matched runtime), and account for offline training / per-scene fitting break-even
- **Physical invariants**: check relative energy drift, momentum conservation, divergence residual, element inversions ($\det\mathbf{F} \le 0$), and contact penetration across rollout horizons
- **Multiple seeds / stochastic runs**: report mean $\pm$ std and check reproducibility
- Flag outliers, blow-up steps, or suspiciously asymmetric baseline configurations

### Step 4: Answer the research question
Lead with the measured result and identify the file or run it came from. Use a table when comparing configurations or seeds. Distinguish a measured trend from a proposed explanation. Suggest a follow-up experiment when it would resolve a question the data leaves open.

If the finding changes a conclusion in the project notes or experiment report, propose the corresponding update.
