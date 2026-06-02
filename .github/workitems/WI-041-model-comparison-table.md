# WI-041 — Model Comparison Table

**Phase:** 4 (11-Jun-2026 to 17-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 27

---

## 🚨 GOVERNANCE INSTRUCTION (READ FIRST)

Before executing any task in this work item, the agent **MUST**:

1. Read `docs/requirements/03-execution-plan.md` in full.
2. Use it as the single source of truth for sequencing, validation depth, commit discipline,
   branch strategy, reproducibility rules, and delivery behavior.
3. Cross-reference every decision against the relevant section before acting.

**Do not proceed without reading `03-execution-plan.md` first.**

---

## MISSION

Build a consolidated model comparison DataFrame in `notebooks/05_model_evaluation.ipynb`
ranking all 5 experiments by Recall (primary), then F1. Flag which models meet the
Section 35 success thresholds.

---

## TASKS

### 1. Build comparison DataFrame (P0)

```python
results = {
    'EXP-01 LR Baseline': {
        'Recall': recall_score(y_test, y_pred),
        'F1': f1_score(y_test, y_pred),
        'ROC-AUC': roc_auc_score(y_test, y_prob),
        'Accuracy': accuracy_score(y_test, y_pred),
    },
    'EXP-02 Decision Tree': {
        'Recall': recall_score(y_test, y_pred_dt),
        'F1': f1_score(y_test, y_pred_dt),
        'ROC-AUC': roc_auc_score(y_test, y_prob_dt),
        'Accuracy': accuracy_score(y_test, y_pred_dt),
    },
    'EXP-03 Random Forest': {
        'Recall': recall_score(y_test, y_pred_rf),
        'F1': f1_score(y_test, y_pred_rf),
        'ROC-AUC': roc_auc_score(y_test, y_prob_rf),
        'Accuracy': accuracy_score(y_test, y_pred_rf),
    },
    'EXP-04 LR Tuned': {
        'Recall': recall_score(y_test, y_pred_lr_tuned),
        'F1': f1_score(y_test, y_pred_lr_tuned),
        'ROC-AUC': roc_auc_score(y_test, y_prob_lr_tuned),
        'Accuracy': accuracy_score(y_test, y_pred_lr_tuned),
    },
    'EXP-05 RF Tuned': {
        'Recall': recall_score(y_test, y_pred_rf_tuned),
        'F1': f1_score(y_test, y_pred_rf_tuned),
        'ROC-AUC': roc_auc_score(y_test, y_prob_rf_tuned),
        'Accuracy': accuracy_score(y_test, y_pred_rf_tuned),
    },
}

comparison_df = pd.DataFrame(results).T.sort_values('Recall', ascending=False)
print(comparison_df.round(4))
```

### 2. Add threshold compliance column (P0)

```python
comparison_df['Meets_Thresholds'] = (
    (comparison_df['Recall'] >= 0.70) &
    (comparison_df['F1'] >= 0.70) &
    (comparison_df['ROC-AUC'] >= 0.75)
)
print(comparison_df)
```

### 3. Markdown interpretation (P0)

Add a markdown cell below the table:
- State which models meet thresholds.
- Identify the top Recall model.
- Note any Recall vs Accuracy trade-offs observed.

---

## CONSTRAINTS

- Sort by Recall descending — recall is the primary metric for churn prediction.
- `Meets_Thresholds` must combine all three criteria with AND logic.

---

## DEFINITION OF DONE

- [ ] Comparison DataFrame built with all 5 experiments
- [ ] Sorted by Recall descending
- [ ] `Meets_Thresholds` column added
- [ ] Markdown interpretation written
- [ ] Notebook committed
