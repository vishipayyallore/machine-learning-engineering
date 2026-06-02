# WI-032 — Baseline Model

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 17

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

Train a Logistic Regression baseline model in `notebooks/04_model_building.ipynb`.
No hyperparameter tuning at this stage — the goal is to establish a reproducible
baseline with documented predictions and probabilities.

---

## TASKS

### 1. Train baseline Logistic Regression (P0)

```python
from sklearn.linear_model import LogisticRegression

lr_baseline = LogisticRegression(random_state=42, max_iter=1000)
lr_baseline.fit(X_train_scaled, y_train)
```

### 2. Produce predictions and probabilities (P0)

```python
y_pred = lr_baseline.predict(X_test_scaled)
y_prob = lr_baseline.predict_proba(X_test_scaled)[:, 1]
```

### 3. Save model artifact (P0)

```python
import joblib
from pathlib import Path

MODELS_DIR = Path('..') / 'models'
MODELS_DIR.mkdir(parents=True, exist_ok=True)
joblib.dump(lr_baseline, MODELS_DIR / 'baseline_model.joblib')
print("Saved: models/baseline_model.joblib")
```

`models/baseline_model.joblib` is a required input for `05_model_evaluation.ipynb` (WI-033).
Save immediately after training so the evaluation notebook is self-contained.

### 4. Log to experiment tracker (P0)

Record EXP-01 in the experiment tracking table (see Section 33 of `03-execution-plan.md`):

| Experiment ID | Features | Model | Scaling | Accuracy | Recall | F1 | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EXP-01 | All post-encoding | Logistic Regression | StandardScaler | TBD | TBD | TBD | Baseline |

### 5. Document why Logistic Regression is the primary model (P0)

Reference the institutional guide: explicitly required as the core model. Binary
classification with interpretable coefficients aligns with business insights objectives.

---

## CONSTRAINTS

- 🚨 `random_state=42` in `LogisticRegression` constructor.
- 🚨 Use `max_iter=1000` to ensure convergence.
- No hyperparameter tuning here — that is WI-038.

---

## WHAT NOT TO DO

- ❌ Do not tune hyperparameters at baseline stage.
- ❌ Do not use a different random state.

---

## STATUS

**Status:** Core artifact complete. Notebook integration and EXP-01 log pending Phase 3.

- `train_logistic_regression()` in `src/modeling/train.py` trains LR with `random_state=42`, `max_iter=1000`, `class_weight='balanced'`.
- `models/baseline_metrics.json` exists with Accuracy=0.730, Recall=0.759, F1=0.599, ROC-AUC=0.824.
- `models/baseline_model.joblib` needs verification; if absent, re-run training script before notebook integration.

## DEFINITION OF DONE

- [x] Logistic Regression baseline trained with `random_state=42` and `max_iter=1000` (in `src/modeling/train.py`)
- [x] Baseline metrics saved to `models/baseline_metrics.json`
- [ ] Predictions and probabilities produced in notebook `04_model_building.ipynb`
- [ ] `models/baseline_model.joblib` saved with `joblib.dump` (verify artifact exists)
- [ ] EXP-01 logged in experiment tracker table
- [ ] Rationale for LR as primary model documented in notebook
- [ ] Notebook committed
