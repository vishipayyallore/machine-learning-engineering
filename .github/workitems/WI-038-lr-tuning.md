# WI-038 — Logistic Regression Tuning

**Phase:** 4 (11-Jun-2026 to 17-Jun-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 25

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

Tune the Logistic Regression model in `notebooks/05_model_evaluation.ipynb` using
`GridSearchCV` optimizing for Recall. Log best hyperparameters and test-set metrics as
EXP-04.

---

## TASKS

### 1. Define parameter grid and run GridSearchCV (P0)

```python
from sklearn.model_selection import GridSearchCV
from sklearn.linear_model import LogisticRegression

param_grid_lr = {
    'C': [0.01, 0.1, 1, 10],
    'penalty': ['l1', 'l2'],
    'solver': ['liblinear'],
}

gs_lr = GridSearchCV(
    LogisticRegression(random_state=42, max_iter=1000),
    param_grid_lr,
    scoring='recall',
    cv=5,
    n_jobs=-1,
)
gs_lr.fit(X_train_scaled, y_train)
print("Best LR params:", gs_lr.best_params_)
print("Best CV Recall:", gs_lr.best_score_.round(4))
```

### 2. Evaluate best model on test set (P0)

```python
y_pred_lr_tuned = gs_lr.best_estimator_.predict(X_test_scaled)
y_prob_lr_tuned = gs_lr.best_estimator_.predict_proba(X_test_scaled)[:, 1]
```

Compute and print all 5 metrics in priority order (Recall → F1 → ROC-AUC → Accuracy).

### 3. Log EXP-04 in experiment tracker (P0)

| Experiment ID | Features | Model | Scaling | Accuracy | Recall | F1 | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EXP-04 | All post-encoding | LR Tuned | StandardScaler | TBD | TBD | TBD | Best params from GridSearchCV |

---

## CONSTRAINTS

- 🚨 `scoring='recall'` in `GridSearchCV` — recall is the primary metric.
- `cv=5` for cross-validation.
- `random_state=42` in `LogisticRegression`.
- Only `liblinear` solver supports both `l1` and `l2` penalties.

---

## DEFINITION OF DONE

- [ ] GridSearchCV completed for LR with `scoring='recall'`
- [ ] Best params printed and documented
- [ ] Tuned model evaluated on test set
- [ ] All 5 metrics computed in priority order
- [ ] EXP-04 logged in experiment tracker
- [ ] Notebook committed
