# WI-042 — Overfitting Check

**Phase:** 4 (11-Jun-2026 to 17-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 28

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

Compare train vs test Recall for all 5 models in `notebooks/05_model_evaluation.ipynb`.
Flag any model where the gap exceeds 10 percentage points as a candidate for overfitting
concern. Document interpretation.

---

## TASKS

### 1. Compute train Recall for each model (P0)

```python
train_recalls = {
    'EXP-01 LR Baseline': recall_score(y_train, lr_baseline.predict(X_train_scaled)),
    'EXP-02 Decision Tree': recall_score(y_train, dt.predict(X_train_scaled)),
    'EXP-03 Random Forest': recall_score(y_train, rf.predict(X_train_scaled)),
    'EXP-04 LR Tuned': recall_score(y_train, gs_lr.best_estimator_.predict(X_train_scaled)),
    'EXP-05 RF Tuned': recall_score(y_train, gs_rf.best_estimator_.predict(X_train_scaled)),
}
```

### 2. Build train-vs-test table (P0)

```python
test_recalls = {
    'EXP-01 LR Baseline': recall_score(y_test, y_pred),
    'EXP-02 Decision Tree': recall_score(y_test, y_pred_dt),
    'EXP-03 Random Forest': recall_score(y_test, y_pred_rf),
    'EXP-04 LR Tuned': recall_score(y_test, y_pred_lr_tuned),
    'EXP-05 RF Tuned': recall_score(y_test, y_pred_rf_tuned),
}

overfit_df = pd.DataFrame({
    'Train Recall': train_recalls,
    'Test Recall': test_recalls,
})
overfit_df['Gap'] = overfit_df['Train Recall'] - overfit_df['Test Recall']
overfit_df['Overfit Flag'] = overfit_df['Gap'] > 0.10
print(overfit_df.round(4))
```

### 3. Markdown: interpret the overfitting table (P0)

Add a markdown cell:
- Name any models where `Overfit Flag = True` and explain the implication.
- Note whether overfitting affects the final model selection recommendation.
- A gap > 0.10 in Recall indicates the model learned training-set noise — mention this.

---

## DEFINITION OF DONE

- [ ] Train Recall computed for all 5 models
- [ ] Train-vs-test table with Gap and Overfit Flag columns built
- [ ] Overfitting interpretation written in markdown
- [ ] Notebook committed
