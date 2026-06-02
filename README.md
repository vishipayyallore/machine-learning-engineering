# Machine Learning Engineering

![Python](https://img.shields.io/badge/Python-3.12+-blue)
![Project](https://img.shields.io/badge/Project-Machine%20Learning%20Engineering-success)
![Status](https://img.shields.io/badge/Status-Active-success)
![Environment](https://img.shields.io/badge/OS-Windows%20%2B%20PowerShell-informational)

## Overview

This repository contains Swamy PKV's personal M.Sc. DSAI (Trimester 2)
machine learning engineering workspace. It focuses on structured,
experimentation-first learning across the ML lifecycle.

I use this repository to build strong foundations and practical
implementation depth across preprocessing, feature engineering, modelling,
evaluation, and workflow discipline.

## Disclaimer - Personal Learning Scope (Swamy Only)

This repository is **Swamy PKV's personal learning and academic project workspace**.
It is **not** maintained as public courseware, a shared tutorial
repository, or a team project.

Swamy is learning through multiple sources, including:

- Books
- Websites and technical documentation
- Research papers
- Video courses

Some governance and support files were brought from another repository
and then customized for this repository's machine-learning-engineering
context.

## Repository Scope

### In Scope

- Topic-based machine learning learning modules
- End-to-end project implementations under `projects/`
- Reusable Python modules under `src/`
- Evaluation-driven experimentation and documentation
- Personal reflections and concept notes

### Out of Scope

- Production deployment systems
- APIs, dashboards, and web applications
- Deep learning / LLM extensions for this capstone

## Current Repository State

The repository currently emphasizes project governance, quality controls,
and reusable tooling while the modelling artifacts are being built
iteratively.

### Active top-level folders

```text
machine-learning-engineering/
├── .claude/
├── .copilot/
├── .cursor/
├── .github/
├── .vscode/
└── tools/
```

### Preferred long-term layout (separation of concerns)

I keep learning content and reusable code separate:

- `modules/` for topic-wise learning artifacts (notes, notebooks,
  exercises, and experiments)
- `projects/` for end-to-end project implementations
- `src/` for reusable Python modules/packages
- `tests/` for unit/integration tests for reusable code
- `datasets/` for dataset assets and references
- `docs/` for structured concept notes and documentation
- `notes/` for quick reflections and working study notes

In this structure, `src/` is never used as a topic index. Topic progression
belongs in `modules/` so the intent is explicit.

When a project needs staged data handling, I keep a governed lifecycle with
raw, interim, and processed data layers.

## Datasets

- Dataset selection varies by module and project goal.
- I document source links and licensing notes alongside each dataset.
- When notebook workflows depend on downloaded data, I keep loader steps
  explicit and reproducible.
- Local snapshot files, when used, are treated as references rather than
  hidden dependencies.

## Workflow

I follow this sequence for each module or project:

1. Problem framing and objective definition
2. Data understanding and quality inspection
3. Data preprocessing and feature engineering
4. Model building and tuning
5. Evaluation, interpretation, and comparison
6. Reflection notes and reproducible packaging

## Evaluation Focus

I track model assessment with:

- Recall
- F1-score
- ROC-AUC
- Accuracy
- Confusion matrix interpretation

Metric priorities and thresholds depend on the specific project use case.

## Environment Setup (PowerShell)

```powershell
$Env:UV_LINK_MODE = "copy"
uv sync
jupyter notebook
```

## Author

**Viswanatha Swamy P K**  
Software Architect | AI Engineering Enthusiast | M.Sc. Data Science &
Artificial Intelligence
