# WI-031 — Scaling Discipline

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 16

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

Apply `StandardScaler` in `notebooks/04_model_building.ipynb`, fitting it **only** on
training data and transforming both training and test data with the fitted object.
This is the data leakage prevention rule — enforce it strictly.

---

## TASKS

### 1. Fit scaler on train only (P0)

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)   # fit + transform on train
X_test_scaled = scaler.transform(X_test)          # transform only on test
```

### 2. Verify scaling (P0)

```python
import pandas as pd
import numpy as np

train_scaled_df = pd.DataFrame(X_train_scaled, columns=X_train.columns)
print("Train mean (should be ~0):", train_scaled_df.mean().abs().max().round(4))
print("Train std (should be ~1):", train_scaled_df.std().mean().round(4))
```

### 3. Save fitted scaler artifact (P0)

```python
import joblib
from pathlib import Path

MODELS_DIR = Path('..') / 'models'
MODELS_DIR.mkdir(parents=True, exist_ok=True)
joblib.dump(scaler, MODELS_DIR / 'scaler.pkl')
print("Saved: models/scaler.pkl")
```

`models/scaler.pkl` is a required input for `05_model_evaluation.ipynb` (WI-033). Save it
immediately after fitting so downstream notebooks can load it without reconstructing it.

### 4. Document the data leakage prevention rule (P0)

Add a prominent markdown cell:

> **Data Leakage Prevention Rule:** The `StandardScaler` was fitted exclusively on
> `X_train`. `X_test` was transformed using the scaler already fitted on training data.
> Fitting the scaler on the full dataset or on `X_test` would introduce data leakage,
> inflating test performance metrics.

---

## CONSTRAINTS

- 🚨 **NEVER** call `fit_transform` on `X_test` — call `transform` only.
- 🚨 **NEVER** fit the scaler on the full dataset before splitting.

---

## WHAT NOT TO DO

- ❌ Do not use `scaler.fit_transform(X_test)`.
- ❌ Do not fit the scaler before the train-test split.

---

## DEFINITION OF DONE

- [ ] `StandardScaler` fitted on `X_train` only
- [ ] `X_test` transformed with the already-fitted scaler
- [ ] Train mean ≈ 0 and std ≈ 1 verified
- [ ] `models/scaler.pkl` saved with `joblib.dump`
- [ ] Data leakage prevention documented in markdown
- [ ] Notebook committed
