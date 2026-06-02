# WI-033 — Metrics

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Sections 18, 35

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

Compute and report all required evaluation metrics for the baseline model in
`notebooks/05_model_evaluation.ipynb`. Present them in priority order: Recall first,
then F1, ROC-AUC, Accuracy.

---

## TASKS

### 1. Bootstrap: load data, model, and generate predictions (P0)

`05_model_evaluation.ipynb` must be **self-contained** — do not assume any variables from
`04_model_building.ipynb` are in scope. `Kernel → Restart & Run All` must pass from cell 1.

Load state from saved artifacts:

```python
from pathlib import Path

import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

# Load processed dataset (saved by WI-028)
df = pd.read_csv(Path('..') / 'data' / '03-processed' / 'telco_features.csv')
X = df.drop(columns=['Churn'])
y = df['Churn']

# Re-apply the same split as WI-030 (stratified 80/20, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# Load scaler (saved by WI-031) and baseline model (saved by WI-032)
scaler = joblib.load(Path('..') / 'models' / 'scaler.pkl')
model = joblib.load(Path('..') / 'models' / 'baseline_model.joblib')

X_test_scaled = scaler.transform(X_test)
y_pred = model.predict(X_test_scaled)
y_prob = model.predict_proba(X_test_scaled)[:, 1]
```

**Blocking dependencies:** `models/scaler.pkl` and `models/baseline_model.joblib` must exist
before this WI runs. WI-031 (Scaling Discipline) saves the scaler; WI-032 (Baseline Model)
saves the model. Complete those first.

### 2. Compute all metrics (P0)

```python
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, classification_report
)

metrics = {
    'Accuracy': accuracy_score(y_test, y_pred),
    'Precision': precision_score(y_test, y_pred),
    'Recall': recall_score(y_test, y_pred),
    'F1': f1_score(y_test, y_pred),
    'ROC-AUC': roc_auc_score(y_test, y_prob)
}
for k, v in metrics.items():
    print(f"{k}: {v:.4f}")
print(classification_report(y_test, y_pred))
```

### 3. Present in priority order (P0)

Display in this order: Recall → F1 → ROC-AUC → Accuracy.
Reason: for churn, missing a churner (False Negative) is more costly than a false alarm.

### 4. Compare against success thresholds (P0)

From Section 35 of `03-execution-plan.md`:

| Metric | Target | Achieved |
| --- | --- | --- |
| Accuracy | 75–85% | TBD |
| Recall | 70%+ | TBD |
| F1 | 70%+ | TBD |
| ROC-AUC | 0.75+ | TBD |

### 5. Update EXP-01 in experiment tracker (P0)

Fill in the metric values for EXP-01 in the tracking table.

---

## CONSTRAINTS

- 🚨 Metric priority rule: Recall > F1 > ROC-AUC > Accuracy.
- Report `classification_report` which includes per-class metrics.

---

## STATUS

**Status:** Metrics artifact complete. Notebook presentation and EXP-01 table pending Phase 3.

Achieved metrics (from `models/baseline_metrics.json`):

| Metric | Target | Achieved |
| --- | --- | --- |
| Accuracy | 75–85% | 73.0% (just below target) |
| Recall | 70%+ | **75.9%** ✓ |
| F1 | 70%+ | 59.9% (below target — review) |
| ROC-AUC | 0.75+ | **0.824** ✓ |

## DEFINITION OF DONE

- [x] All 5 metrics computed and saved to `models/baseline_metrics.json`
- [ ] Metrics presented in priority order (Recall first) in notebook `05_model_evaluation.ipynb`
- [ ] Compared against Section 35 thresholds in notebook
- [ ] EXP-01 updated in experiment tracker
- [ ] Notebook committed
