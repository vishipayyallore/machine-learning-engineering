# WI-037 — Random Forest Benchmark

**Phase:** 4 (11-Jun-2026 to 17-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 24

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

Train a Random Forest classifier in `notebooks/05_model_evaluation.ipynb` as a second
benchmark. Log as EXP-03. No tuning at this stage — establish a reproducible baseline
ensemble score for comparison.

---

## TASKS

### 1. Train Random Forest (P0)

```python
from sklearn.ensemble import RandomForestClassifier

rf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
rf.fit(X_train_scaled, y_train)
y_pred_rf = rf.predict(X_test_scaled)
y_prob_rf = rf.predict_proba(X_test_scaled)[:, 1]
```

### 2. Compute and print metrics in priority order (P0)

Report: Recall → F1 → ROC-AUC → Accuracy.

```python
metrics_rf = {
    'Recall': recall_score(y_test, y_pred_rf),
    'F1': f1_score(y_test, y_pred_rf),
    'ROC-AUC': roc_auc_score(y_test, y_prob_rf),
    'Accuracy': accuracy_score(y_test, y_pred_rf),
}
for k, v in metrics_rf.items():
    print(f"{k}: {v:.4f}")
```

### 3. Log EXP-03 in experiment tracker (P0)

| Experiment ID | Features | Model | Scaling | Accuracy | Recall | F1 | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EXP-03 | All post-encoding | Random Forest | StandardScaler | TBD | TBD | TBD | n_estimators=100, benchmark |

---

## CONSTRAINTS

- 🚨 `random_state=42`, `n_estimators=100` — do not change.
- No hyperparameter tuning at this step — that is WI-039.

---

## DEFINITION OF DONE

- [ ] Random Forest trained with `random_state=42`, `n_estimators=100`
- [ ] Predictions and probabilities produced
- [ ] All 5 metrics computed and printed in priority order
- [ ] EXP-03 logged in experiment tracker
- [ ] Notebook committed
