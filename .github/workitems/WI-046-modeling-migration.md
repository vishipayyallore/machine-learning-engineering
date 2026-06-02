# WI-046 — Modeling Migration

**Phase:** 5 (18-Jun-2026 to 24-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 32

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

Migrate all modeling content from `notebooks/04_model_building.ipynb` and
`notebooks/05_model_evaluation.ipynb` into Sections 4–10 of
`notebooks/final_consolidated.ipynb`. No cross-notebook variable dependencies permitted.

---

## TASKS

### 1. Migrate preprocessing and scaling — Sections 4–6 (P0)

- **Section 4 (Data Preprocessing):** TotalCharges blank-to-NaN fix, dtype corrections,
  target encoding (Churn → 0/1), drop `customerID`.
- **Section 5 (Feature Engineering):** TenureGroup, TotalServices, AvgMonthlyRevenue,
  ContractRisk, `pd.get_dummies(drop_first=True)`.
- **Section 6 (Train-Test Split and Scaling):** Stratified split, `StandardScaler`
  fit on train only, transform test. Data leakage prevention markdown cell **must** be present.

### 2. Migrate model training and evaluation — Sections 7–10 (P0)

- **Section 7 (Baseline Model):** EXP-01 LR baseline, metrics, confusion matrix.
- **Section 8 (Model Comparison):** EXP-02 and EXP-03, comparison table, ROC curves.
- **Section 9 (Hyperparameter Tuning):** EXP-04 and EXP-05, GridSearchCV results.
- **Section 10 (Best Model Selection):** Experiment tracker table, selection criteria,
  decision rationale, `joblib.dump()` saves.

### 3. Verify no cross-notebook dependencies (P0)

The consolidated notebook must load data from `../data/03-processed/telco_features.csv`
directly — it must not rely on objects computed in any other notebook.

---

## CONSTRAINTS

- 🚨 Data leakage prevention rule markdown cell must be present in Section 6.
- All `RANDOM_STATE = 42` references use the constant defined in cell 1.
- `models/best_model.pkl` and `models/scaler.pkl` saved within this notebook.

---

## DEFINITION OF DONE

- [ ] Sections 4–6 (preprocessing, features, split/scale) migrated
- [ ] Data leakage prevention markdown cell present in Section 6
- [ ] Sections 7–10 (modeling, evaluation, selection) migrated
- [ ] No cross-notebook variable dependencies
- [ ] Experiment tracker table fully populated
- [ ] Notebook committed
