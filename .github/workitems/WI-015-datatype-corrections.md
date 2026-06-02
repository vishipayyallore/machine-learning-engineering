# WI-015 — Datatype Corrections

**Phase:** 2 (26-May-2026 to 03-Jun-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 11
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

Fix all datatype issues in `notebooks/02_data_preprocessing.ipynb`. The primary known issue
is `TotalCharges` stored as object instead of float. Verify all numeric columns are
correctly typed after correction.

---

## TASKS

### 1. Convert `TotalCharges` to numeric (P0)

```python
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
print(df['TotalCharges'].dtype)
print(df['TotalCharges'].isnull().sum())  # Count coerced NaNs
```

### 2. Verify all numeric columns (P0)

```python
df[['tenure', 'MonthlyCharges', 'TotalCharges']].dtypes
df[['tenure', 'MonthlyCharges', 'TotalCharges']].describe()
```

### 3. Check `SeniorCitizen` encoding (P1)

`SeniorCitizen` is stored as int (0/1). Verify this is correct and document it.

### 4. Document corrections in markdown (P0)

For each correction: what was wrong, what was done, what the result is.

---

## WHAT NOT TO DO

- ❌ Do not use `astype(float)` directly on columns with blanks — use `pd.to_numeric(errors='coerce')`.
- ❌ Do not modify `data/01-raw/`.

---

## WHAT TO DO

- ✅ Convert `TotalCharges` to float.
- ✅ Verify all numeric columns post-correction.
- ✅ Document every correction in markdown.
- ✅ Commit with `feat: datatype corrections`.

---

## DEFINITION OF DONE

- [x] `TotalCharges` is float64
- [x] All numeric columns have correct dtypes
- [x] `df.info()` shows no unexpected object columns for numeric features
- [x] Corrections documented in markdown
- [x] Notebook committed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm `TotalCharges` is coerced to numeric via `coerce_total_charges()` in `src/data_preprocessing/preprocess.py`, applied in `notebooks/02_data_preprocessing.ipynb` §2 (cell 5). Implementation uses `pd.to_numeric(replace(r"^\s*$", pd.NA, regex=True))`, semantically equivalent to `pd.to_numeric(errors='coerce')` against blank strings.
- [x] Confirm `df['TotalCharges'].dtype` is printed as `float64` and the post-coercion null count is shown.
- [x] Confirm `tenure`, `MonthlyCharges`, `TotalCharges` dtype verification is present — notebook 02 §6 (cell 17) prints all dtypes; notebook 01 cell 25 lists the same dtypes pre-coercion for contrast.
- [x] Confirm `SeniorCitizen` encoding is documented — explicit "numeric binary (0/1)" call-out lives in `notebooks/01_data_understanding.ipynb` §6 (cells 24–26) and §1 numeric summary; notebook 02 §6 prints the dtype implicitly.
- [x] Confirm corrections are documented in markdown cells in both notebooks.
- [x] Confirm `data/01-raw/Telco_customer_churn.xlsx` remains byte-identical (the `References.md` documentation refresh is acknowledged in WI-001).
- [x] Confirm notebook JSON remains valid and loadable.

### Validation Summary

- **Anomaly observation (notebook 01 §1, §6):** `TotalCharges` is stored as `object` in the raw workbook; 11 blank-string entries hide as non-null. `SeniorCitizen` is documented as a `int64` binary (0/1) flag rather than a string `Yes/No`.
- **Correction (notebook 02 §2):** `coerce_total_charges()` converts to `float64` with `NaN` for the 11 blanks; the null count is printed.
- **Post-correction verification (notebook 02 §6, cell 17):** `df.dtypes.to_string()` confirms `tenure: int64`, `MonthlyCharges: float64`, `TotalCharges: float64`, `SeniorCitizen: int64`, and that no unexpected `object` typing remains for numeric features.
- Corrections documented in markdown; `data/01-raw/Telco_customer_churn.xlsx` byte-identical; notebook JSON validation passes.
