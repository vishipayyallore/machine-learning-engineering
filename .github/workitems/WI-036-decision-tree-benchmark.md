# WI-036 — Decision Tree Benchmark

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

Train a Decision Tree classifier in `notebooks/05_model_evaluation.ipynb` as a comparison
benchmark against the Logistic Regression baseline. No tuning — just a reproducible EXP-02
entry in the experiment tracker.

---

## TASKS

### 1. Train Decision Tree (P0)

```python
from sklearn.tree import DecisionTreeClassifier

dt = DecisionTreeClassifier(random_state=42, max_depth=5)
dt.fit(X_train_scaled, y_train)
y_pred_dt = dt.predict(X_test_scaled)
y_prob_dt = dt.predict_proba(X_test_scaled)[:, 1]
```

### 2. Compute and print metrics in priority order (P0)

Reuse the metric block from WI-033. Report: Recall → F1 → ROC-AUC → Accuracy.

```python
metrics_dt = {
    'Recall': recall_score(y_test, y_pred_dt),
    'F1': f1_score(y_test, y_pred_dt),
    'ROC-AUC': roc_auc_score(y_test, y_prob_dt),
    'Accuracy': accuracy_score(y_test, y_pred_dt),
}
for k, v in metrics_dt.items():
    print(f"{k}: {v:.4f}")
```

### 3. Log EXP-02 in experiment tracker (P0)

| Experiment ID | Features | Model | Scaling | Accuracy | Recall | F1 | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EXP-02 | All post-encoding | Decision Tree | StandardScaler | TBD | TBD | TBD | max_depth=5, benchmark |

---

## CONSTRAINTS

- 🚨 `random_state=42` required — do not change.
- `max_depth=5` to prevent unconstrained overfitting at benchmark stage.
- No hyperparameter tuning at this step — that is WI-039.

## FALLBACK — IF TIME-PRESSURED

Per `docs/requirements/03-execution-plan.md` Section 21, Decision Tree may be dropped under
time pressure. If this WI is skipped:

1. Add a markdown cell in `notebooks/05_model_evaluation.ipynb` explicitly recording the
   decision: "EXP-02 Decision Tree was not executed due to time pressure per execution plan
   Section 21 fallback rule."
2. Log EXP-02 as `SKIPPED` in the experiment tracker table with a `Notes` entry explaining
   the fallback.
3. Do **not** skip silently — the gap must be documented before WI-043 (best model decision).

---

## DEFINITION OF DONE

- [ ] Decision Tree trained with `random_state=42`, `max_depth=5`
- [ ] Predictions and probabilities produced
- [ ] All 5 metrics computed and printed in priority order
- [ ] EXP-02 logged in experiment tracker
- [ ] Notebook committed
