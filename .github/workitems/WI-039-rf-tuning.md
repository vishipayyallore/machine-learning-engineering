# WI-039 — Random Forest Tuning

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

Tune the Random Forest model in `notebooks/05_model_evaluation.ipynb` using `GridSearchCV`
optimizing for Recall. Log best hyperparameters and test-set metrics as EXP-05.

---

## TASKS

### 1. Define parameter grid and run GridSearchCV (P0)

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV

param_grid_rf = {
    'n_estimators': [100, 200],
    'max_depth': [5, 10, None],
    'min_samples_split': [2, 5],
}

gs_rf = GridSearchCV(
    RandomForestClassifier(random_state=42, n_jobs=-1),
    param_grid_rf,
    scoring='recall',
    cv=5,
    n_jobs=-1,
)
gs_rf.fit(X_train_scaled, y_train)
print("Best RF params:", gs_rf.best_params_)
print("Best CV Recall:", gs_rf.best_score_.round(4))
```

### 2. Evaluate best model on test set (P0)

```python
y_pred_rf_tuned = gs_rf.best_estimator_.predict(X_test_scaled)
y_prob_rf_tuned = gs_rf.best_estimator_.predict_proba(X_test_scaled)[:, 1]
```

Compute and print all 5 metrics in priority order (Recall → F1 → ROC-AUC → Accuracy).

### 3. Log EXP-05 in experiment tracker (P0)

| Experiment ID | Features | Model | Scaling | Accuracy | Recall | F1 | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EXP-05 | All post-encoding | RF Tuned | StandardScaler | TBD | TBD | TBD | Best params from GridSearchCV |

---

## CONSTRAINTS

- 🚨 `scoring='recall'` in `GridSearchCV`.
- `cv=5`, `random_state=42`.
- Grid is intentionally small — exhaustive search is not required at this academic stage.

---

## DEFINITION OF DONE

- [ ] GridSearchCV completed for RF with `scoring='recall'`
- [ ] Best params printed and documented
- [ ] Tuned model evaluated on test set
- [ ] All 5 metrics computed in priority order
- [ ] EXP-05 logged in experiment tracker
- [ ] Notebook committed
