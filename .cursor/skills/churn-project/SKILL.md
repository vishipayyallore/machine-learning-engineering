---
name: churn-project
description: Context and standards for the Customer Churn Prediction ML project — scope, workflow, dataset, models, and evaluation standards.
---

# Customer Churn Prediction ML

**Scope:** Swamy PKV's personal Advanced Apex Project. See `README.md` and `.cursor/rules/swamy_personal_learning_only.mdc`.

## Project Overview

End-to-end ML pipeline to predict customer churn using the IBM Telco Customer Churn Dataset.

## Dataset loading policy (KaggleHub)

Notebooks acquire the dataset via `kagglehub`. The local Excel snapshot under `data/01-raw/`
is a read-only offline fallback for CI and offline reruns.

```python
from pathlib import Path

import kagglehub
import pandas as pd

dataset_dir = kagglehub.dataset_download("blastchar/telco-customer-churn")
csv_path = next(Path(dataset_dir).glob("*.csv"))
df_raw = pd.read_csv(csv_path)
```

Full policy: `.github/copilot-instructions.md` and `.cursor/rules/06_source_material_rules.mdc`.

## ML Workflow (Notebook Sequence)

| Notebook | Purpose |
|----------|---------|
| `01_data_understanding.ipynb` | Dataset exploration and EDA |
| `02_data_preprocessing.ipynb` | Cleaning and preprocessing |
| `03_feature_engineering.ipynb` | Feature creation and transformation |
| `04_model_building.ipynb` | Train-test split, scaling, LR baseline, artifact save |
| `05_model_evaluation.ipynb` | Metrics, DT/RF benchmarks, tuning, comparison, best model |
| `final_consolidated.ipynb` | **Single submission notebook** — updated per phase gate; must run clean end-to-end |

## Experiment Tracking

All model runs must be logged in this table (paste into consolidated notebook and final report):

| Experiment ID | Model | Scaling | Accuracy | Recall | F1 | Notes |
|--------------|-------|---------|----------|--------|----|-------|
| EXP-01 | Logistic Regression | StandardScaler | | | | Baseline |
| EXP-02 | Decision Tree | StandardScaler | | | | Benchmark |
| EXP-03 | Random Forest | StandardScaler | | | | Benchmark |
| EXP-04 | Logistic Regression | StandardScaler | | | | Tuned (GridSearchCV) |
| EXP-05 | Random Forest | StandardScaler | | | | Tuned (GridSearchCV) |

## Models

- Baseline: Logistic Regression
- Comparative: Decision Tree, Random Forest

## Evaluation Priority

Recall is the primary metric — missing a churner is more costly than a false alarm.

**Expected thresholds** (stop tuning once met): Accuracy 75–85%, Recall ≥ 70%, F1 ≥ 70%, ROC-AUC ≥ 0.75.

**Out of scope:** XGBoost, ANN, Deep Learning, LLMs, APIs, dashboards, deployment, MLOps.

## Submission Packaging (Self-Contained)

- Any milestone package under `submissions/` must be self-contained for reviewer hand-off.
- Keep all referenced evidence (figures, artifacts, supporting files) inside the same submission folder.
- Avoid references that require parent repository paths outside the package.
- Do not include internal work-item IDs (for example `WI-xxx`) in student-facing submission artifacts.

## Related

- **CI commands:** `.github/skills/ci-checks/SKILL.md`
- **Workspace review:** `.github/skills/workspace-review/SKILL.md`
- **Subagent:** `.cursor/agents/ml-ci-verify.md`
