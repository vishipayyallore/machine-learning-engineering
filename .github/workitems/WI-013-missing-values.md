# WI-013 — Missing Values

**Phase:** 2 (26-May-2026 to 03-Jun-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 10
**Status:** Done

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

Profile missingness across all columns in `notebooks/02_data_preprocessing.ipynb`.
Pay specific attention to `TotalCharges` which often contains blank strings that masquerade
as non-null values. Justify every imputation or removal decision.

---

## TASKS

### 1. Profile missingness (P0)

```python
print(df.isnull().sum())
print(df.isnull().mean().round(3))
```

Also check for blank strings in object columns:

```python
(df == ' ').sum()
```

### 2. Handle `TotalCharges` blanks (P0)

`TotalCharges` contains blank strings for new customers (tenure = 0). Strategy:
- Convert to numeric with `pd.to_numeric(errors='coerce')`.
- Impute blanks with 0 (new customers have no charges) OR drop rows — document the choice.

### 3. Document every decision (P0)

For each missing value treatment, write a markdown cell explaining:
- Why the value is missing (business reason if known).
- Which strategy was chosen (impute / drop / leave).
- Why this strategy is appropriate.

---

## CONSTRAINTS

- 🚨 Data leakage rule: any imputation fitted on training data must be applied to test data
  using the fitted object. Do not fit on the full dataset at this stage.

---

## WHAT NOT TO DO

- ❌ Do not silently drop rows without documenting the count and reason.
- ❌ Do not impute with complex models at this stage — use simple strategies.

---

## WHAT TO DO

- ✅ Profile with `isnull()` and blank string check.
- ✅ Handle `TotalCharges` blanks explicitly.
- ✅ Document every decision in markdown.
- ✅ Commit with `feat: missing value analysis and handling`.

---

## DEFINITION OF DONE

- [x] Missingness profiled for all columns
- [x] Blank string check run
- [x] `TotalCharges` blanks handled and documented
- [x] Every treatment decision justified in markdown
- [x] Notebook committed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm the missing-value profile (`isnull().sum()` + blank-string scan `(df == ' ').sum()`) is present — verified in `notebooks/01_data_understanding.ipynb` §4 (cell 19).
- [x] Confirm `TotalCharges` blank handling is executed in `notebooks/02_data_preprocessing.ipynb` §2–§3 using the reusable helper `coerce_total_charges()` (equivalent to `pd.to_numeric(..., errors='coerce')` against blank strings) followed by `dropna(subset=['TotalCharges'])`.
- [x] Confirm every missing-value treatment decision is justified in a markdown cell.
- [x] Confirm `data/01-raw/Telco_customer_churn.xlsx` remains byte-identical (the `References.md` documentation refresh in commit `92b3e60` is acknowledged in WI-001).
- [x] Confirm notebook JSON remains valid and loadable.

### Validation Summary

- **Profile (notebook 01 §4):** Missingness scan combines `df.isnull().sum()` and `(df == " ").sum()` in a single table; identifies 11 blank `TotalCharges` entries, all at `tenure = 0`. Result: every other column is fully populated.
- **Handling (notebook 02 §2–§3):** `coerce_total_charges()` converts blank strings to `NaN`; the 11 affected rows are dropped (loss < 0.2%, 7,032 rows retained). The alternative of imputing `0` is documented and rejected because it is semantically indistinguishable from a genuine zero-charge account.
- Treatment decisions justified in markdown cells in both notebooks.
- `data/01-raw/Telco_customer_churn.xlsx` is byte-identical to placement; notebook JSON validation passes.
