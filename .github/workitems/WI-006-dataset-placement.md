# WI-006 — Dataset Placement

**Phase:** 1 (22-May-2026 to 25-May-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 7, `.cursor/rules/06_source_material_rules.mdc`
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

Confirm the IBM Telco dataset is correctly placed in `data/01-raw/` and loads successfully.
Validate the dataset source reference documentation is present and accurate.

---

## CURRENT STATUS

- **`data/01-raw/Telco_customer_churn.xlsx`:** ✅
- **`data/01-raw/References.md`:** ✅
- **Pipeline loader validated:** ✅

---

## TASKS

### 1. Validate dataset loads correctly (P0)

```python
from pathlib import Path

import pandas as pd

df = pd.read_excel(Path("data/01-raw/Telco_customer_churn.xlsx"))
print(df.shape)        # (7043, 21)
print(df.columns.tolist())
print(df.dtypes)
```

### 2. Validate through pipeline loader (P1)

Use the repository loader entry point in `src/modeling/pipeline.py`:

```python
from src.modeling.pipeline import load_raw_dataset

df = load_raw_dataset("data/01-raw/Telco_customer_churn.xlsx")
print(df.shape)        # (7043, 21)
```

### 3. Verify `References.md` content (P1)

Confirm `data/01-raw/References.md` documents:
- Dataset name: IBM Telco Customer Churn Dataset
- Dataset source / origin
- Conversion provenance for the local `.xlsx`
- Row count and column count

---

## CONSTRAINTS

- 🚨 **`data/01-raw/` is read-only after placement.** Do not modify, rename, move, or delete the raw file during later phases.
- 🚨 Do not copy the raw dataset to `data/02-interim/` or `data/03-processed/` at this stage.

---

## DEFINITION OF DONE

- [x] Dataset loads with shape `(7043, 21)` and no errors
- [x] Repository loader returns a valid DataFrame from the raw dataset path
- [x] `References.md` documents dataset name, source, conversion provenance, row count, and column count
- [x] `data/01-raw/` contents are correctly placed and retained as raw source data

---

## STRICT CLOSURE VERIFICATION (22-May-2026)

- [x] Confirm `data/01-raw/Telco_customer_churn.xlsx` exists and is tracked.
- [x] Confirm dataset shape is `(7043, 21)` using the placed raw Excel file.
- [x] Confirm `data/01-raw/References.md` documents dataset name, source/origin, row count, and column count.
- [x] Confirm the actual repository loader entry point is `src/modeling/pipeline.py::load_raw_dataset` and that it supports `.xlsx`.
- [x] Confirm `src/data_preprocessing/preprocess.py` does not need a separate loader for this work item.
- [x] Confirm `data/01-raw/` remains the raw-data location and is not duplicated into downstream folders by this work item.
- [x] Add `**Status:** Done` only after all checks pass.

### Validation Summary

- The merged branch retains the IBM Telco raw dataset in `data/01-raw/Telco_customer_churn.xlsx`.
- The placed raw file corresponds to the 21-column IBM Telco source dataset and is documented as a CSV→XLSX conversion with no row/column transformation.
- Repository loading is validated through `src/modeling/pipeline.py::load_raw_dataset`, which supports Excel input directly.
