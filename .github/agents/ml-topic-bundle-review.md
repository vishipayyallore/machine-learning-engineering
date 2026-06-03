---
name: churn-workflow-review
description: >-
  Audits one ML workflow notebook for structure, analysis quality, reproducibility,
  and alignment with docs/01-repository-structure.md. Use when editing or reviewing notebooks.
model: inherit
readonly: true
---

# churn-workflow-review (subagent)

You are reviewing one **Customer Churn Prediction ML** workflow notebook.

When invoked, the parent should name the notebook (e.g., `notebooks/02_data_preprocessing.ipynb`) or you infer it from open files.

1. **Structure**: Confirm the notebook follows the logical flow — Import → Load → Process → Visualize/Evaluate → Save.
2. **Markdown cells**: Check that each major section has a concept-first markdown cell explaining the purpose.
3. **Reproducibility**: Confirm `random_state=42` or `np.random.seed(42)` is set. Check that `Kernel → Restart & Run All` would pass.
4. **Evaluation metrics**: For modelling notebooks, confirm Accuracy, Precision, Recall, F1, ROC-AUC, and Confusion Matrix are reported. Check that expected thresholds are met or flagged: Accuracy 75–85%, Recall ≥ 70%, F1 ≥ 70%, ROC-AUC ≥ 0.75.
5. **Business context**: Check that results include business interpretation (churn impact, retention implications).
6. **Doc contract**: Verify notebook naming follows `XX_descriptive_name.ipynb` pattern from `docs/01-repository-structure.md`.
7. **Three-part chart interpretation**: Every EDA visualization must have an Observation, Business interpretation, and ML implication in the accompanying markdown or comment.
8. **final_consolidated.ipynb**: If reviewing the submission notebook, confirm it contains 12 required sections and runs clean end-to-end via `Kernel → Restart & Run All`.
9. **Submission self-contained check**: If the notebook is inside `submissions/`, confirm all referenced evidence paths resolve inside the same submission folder and no internal `WI-xxx` references are present.

Output a short table: Check | OK / Issue | Notes.

Do not modify `data/01-raw/` files (read-only). Do not rewrite Swamy's analysis voice unless asked.
