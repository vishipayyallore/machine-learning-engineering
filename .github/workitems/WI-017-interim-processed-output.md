# WI-017 — Interim Processed Output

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

Save the cleaned intermediate dataset (after missing value handling, datatype corrections,
and target encoding) to `data/02-interim/` so downstream notebooks can load it directly
without re-running preprocessing steps.

---

## TASKS

### 1. Save cleaned dataset (P0)

```python
from pathlib import Path

DATA_INTERIM = Path("../data/02-interim")
DATA_INTERIM.mkdir(parents=True, exist_ok=True)

df.to_csv(DATA_INTERIM / "telco_cleaned.csv", index=False)
print(f"Saved: {df.shape}")
```

### 2. Verify the saved file loads correctly (P0)

```python
df_check = pd.read_csv(DATA_INTERIM / "telco_cleaned.csv")
print(df_check.shape)
print(df_check['Churn'].value_counts())
```

### 3. Document what this file contains (P1)

Add a markdown cell describing:
- Source: raw Telco dataset
- Transformations applied: missing values handled, datatypes corrected, target encoded
- Row count and column count
- Intended consumer: `03_feature_engineering.ipynb`

---

## CONSTRAINTS

- 🚨 `data/01-raw/` is read-only — save to `data/02-interim/` only.
- Save as CSV, not Excel — downstream notebooks use `pd.read_csv()`.

---

## WHAT NOT TO DO

- ❌ Do not overwrite `data/01-raw/`.
- ❌ Do not apply feature engineering here — that is Phase 3.

---

## WHAT TO DO

- ✅ Save `telco_cleaned.csv` to `data/02-interim/`.
- ✅ Verify load-back produces correct shape and values.
- ✅ Commit with `feat: save cleaned interim dataset`.

---

## DEFINITION OF DONE

- [x] `data/02-interim/telco_cleaned.csv` saved with correct shape
- [x] Load-back verification passes
- [x] Contents documented in markdown
- [x] Notebook committed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm `data/02-interim/telco_cleaned.csv` exists and is tracked.
- [x] Confirm save cell uses `df.to_csv(DATA_INTERIM / "telco_cleaned.csv", index=False)`.
- [x] Confirm load-back cell `pd.read_csv(DATA_INTERIM / "telco_cleaned.csv")` verifies shape and `Churn` value counts.
- [x] Confirm markdown cell documents source, transformations applied, row/column count, and intended consumer (`03_feature_engineering.ipynb`).
- [x] Confirm `data/01-raw/` remains unmodified.
- [x] Confirm notebook JSON remains valid and loadable.

### Validation Summary

- `data/02-interim/telco_cleaned.csv` saved from `notebooks/02_data_preprocessing.ipynb` after missing value handling, datatype corrections, and target encoding.
- Load-back verification confirms correct shape and `Churn` binary distribution.
- Contents documented in markdown with source, transformations, and intended consumer.
- `data/01-raw/` untouched; notebook JSON validation passes.
