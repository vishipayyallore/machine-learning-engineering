---
name: churn-workflow
description: >-
  Workflow notebook standards for Customer Churn Prediction ML — notebook sequence, naming,
  quality checklist, and definition of done. Use when adding or reviewing a notebook.
---

# Workflow Notebook Standards — Customer Churn Prediction ML

**Applies to**: `customer-churn-prediction-ml` **only**.
**Canonical governance**: `.github/copilot-instructions.md` and `docs/01-repository-structure.md`.

## Notebook Sequence

| # | Notebook | Purpose |
|---|----------|---------|
| 01 | `01_data_understanding.ipynb` | EDA — churn distribution, feature distributions, correlations |
| 02 | `02_data_preprocessing.ipynb` | Missing value handling, encoding, scaling |
| 03 | `03_feature_engineering.ipynb` | Tenure groups, service aggregations, risk indicators |
| 04 | `04_model_building.ipynb` | Train-test split, scaling, Logistic Regression baseline, artifact save |
| 05 | `05_model_evaluation.ipynb` | Metrics, Decision Tree/Random Forest benchmarks, tuning, comparison |
| 99 | `final_consolidated.ipynb` | **Single submission notebook** — updated at each phase gate; 12 required sections; must run clean end-to-end |

## Standards (per notebook)

- [ ] Markdown concept cell before each major section.
- [ ] Fixed seed: `random_state=42` or `np.random.seed(42)`.
- [ ] `Kernel → Restart & Run All` passes without error.
- [ ] Visualizations have titles, axis labels, legends.
- [ ] Evaluation notebooks report Accuracy, Precision, Recall, F1, ROC-AUC, Confusion Matrix.
- [ ] Business interpretation accompanies technical results.
- [ ] Dataset loaded via `kagglehub.dataset_download("blastchar/telco-customer-churn")`; the local Excel snapshot under `data/01-raw/` is treated as offline fallback only.

## Definition of done (per notebook)

- [ ] Named correctly: `XX_descriptive_name.ipynb`.
- [ ] Passes CI notebook JSON parse.
- [ ] No broken internal links.
- [ ] Clean kernel run verified.

## Related

- **Subagent:** `.cursor/agents/ml-topic-bundle-review.md` (one notebook pass)
- **CI commands:** `.github/skills/ci-checks/SKILL.md`
