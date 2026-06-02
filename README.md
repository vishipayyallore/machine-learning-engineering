# Customer Churn Prediction - ML Engineering

![Python](https://img.shields.io/badge/Python-3.12+-blue)
![Project](https://img.shields.io/badge/Project-Customer%20Churn-success)
![Status](https://img.shields.io/badge/Status-Active-success)
![Environment](https://img.shields.io/badge/OS-Windows%20%2B%20PowerShell-informational)

## Overview

This repository contains Swamy PKV's M.Sc. DSAI (Trimester 2) Advanced
Apex Project for customer churn prediction. It focuses on an end-to-end,
experimentation-first machine learning workflow using the IBM Telco
Customer Churn dataset.

The project goal is to build a reliable churn prediction pipeline with
strong business interpretation, with recall as the primary optimization
priority.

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
and then customized for this repository's customer churn project context.

## Project Scope

### In Scope

- Customer churn prediction using the IBM Telco Customer Churn dataset
- Logistic Regression baseline
- Decision Tree and Random Forest benchmarking
- GridSearchCV-based tuning for selected models
- Business-focused model interpretation (customer retention impact)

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

### Planned ML workflow layout (project target)

- `data/01-raw/` (immutable source data)
- `data/02-interim/` (cleaned intermediate artifacts)
- `data/03-processed/` (model-ready datasets)
- `notebooks/` (numbered workflow notebooks)
- `src/` (reusable preprocessing, feature, modelling, and evaluation
  modules)
- `models/` (serialized best model and scaler)
- `reports/figures/` (report visuals)
- `tests/` (pytest validation for `src/`)

## Dataset

- **Dataset:** IBM Telco Customer Churn
- **Source:** [Kaggle - blastchar/telco-customer-churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
- **Primary loader policy:** use
  `kagglehub.dataset_download("blastchar/telco-customer-churn")` inside
  notebooks
- **Local Excel file note:** `data/01-raw/Telco_customer_churn.xlsx` is
  treated as an offline snapshot, not the
  primary loading path

## Workflow

The project workflow follows this sequence:

1. Data understanding and quality inspection
2. Data preprocessing (missing values, typing, encoding strategy)
3. Feature engineering with business rationale
4. Model training and tuning
5. Evaluation and comparison using recall-first criteria
6. Consolidation in a final notebook/report package

## Evaluation Focus

The model assessment tracks:

- Recall (priority metric)
- F1-score
- ROC-AUC
- Accuracy
- Confusion matrix interpretation

Target performance is aligned to project guidance (Accuracy 75-85%,
Recall >= 70%, F1 >= 70%, ROC-AUC >= 0.75).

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
