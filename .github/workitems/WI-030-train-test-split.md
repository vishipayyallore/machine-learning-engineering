# WI-030 — Train-Test Split

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 15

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

Perform a reproducible stratified train-test split in `notebooks/04_model_building.ipynb`
using `RANDOM_STATE = 42` and `stratify=y`. Verify class balance is preserved in both splits.

---

## TASKS

### 1. Self-contained load from disk (P0)

`04_model_building.ipynb` must be **self-contained** — do not assume `df_encoded` or any
other variable is in scope from `03_feature_engineering.ipynb`. `Kernel → Restart & Run All`
must pass from cell 1.

```python
import pandas as pd
from pathlib import Path

df_encoded = pd.read_csv(Path('..') / 'data' / '03-processed' / 'telco_features.csv')
print("Loaded:", df_encoded.shape)
assert df_encoded.select_dtypes(include='object').empty, "Unexpected object columns — check encoding"
```

This cell is the required first code cell of `04_model_building.ipynb`.

### 2. Prepare features and target (P0)

```python
X = df_encoded.drop(columns=['Churn'])
y = df_encoded['Churn']
print(f"Features: {X.shape[1]}, Samples: {X.shape[0]}")
```

### 3. Perform stratified split (P0)

```python
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y
)
print(f"Train: {X_train.shape}, Test: {X_test.shape}")
```

### 4. Verify class balance preserved (P0)

```python
print("Train churn rate:", y_train.mean().round(3))
print("Test churn rate:", y_test.mean().round(3))
# Both values should be close to the overall churn rate
```

### 5. Document rationale (P0)

- Why 80/20 split: standard for this dataset size.
- Why `stratify=y`: ensures minority class (churners) is proportionally represented in both splits.
- Why `RANDOM_STATE = 42`: reproducibility across all experiments.

---

## CONSTRAINTS

- 🚨 `RANDOM_STATE = 42` — non-negotiable for reproducibility.
- 🚨 `stratify=y` — required due to class imbalance.

---

## WHAT NOT TO DO

- ❌ Do not use a different random state.
- ❌ Do not split without stratification.
- ❌ Do not fit any preprocessing object on the full dataset.

---

## STATUS

**Status:** `src/` implementation complete. Notebook integration pending Phase 3.

- `train_logistic_regression()` in `src/modeling/train.py` uses `stratify=y` and `random_state=42`.
- Notebook `04_model_building.ipynb` must implement the self-contained load from `data/03-processed/` when WI-028 (processed dataset) is complete.

## DEFINITION OF DONE

- [x] Stratified split logic implemented in `src/modeling/train.py` with `stratify=y` and `random_state=42`
- [ ] Self-contained load from `data/03-processed/telco_features.csv` as first code cell in `04_model_building.ipynb`
- [ ] 80/20 split with `stratify=y` and `random_state=42` in notebook
- [ ] Train and test shapes documented
- [ ] Class balance verified (churn rates within ±1% of each other)
- [ ] Rationale documented in markdown
- [ ] Notebook committed
