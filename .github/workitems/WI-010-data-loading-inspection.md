# WI-010 — Data Loading and Inspection

**Phase:** 2 (26-May-2026 to 03-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 9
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

Load the Telco dataset in `notebooks/01_data_understanding.ipynb` and produce a structured
inspection section covering shape, types, statistics, and candidate feature roles.

---

## TASKS

### 1. Load dataset (P0)

```python
import pandas as pd
from pathlib import Path

DATA_RAW = Path("../data/01-raw")
df = pd.read_excel(DATA_RAW / "Telco_customer_churn.xlsx")
```

### 2. Run standard inspection (P0)

```python
print(df.shape)
df.head()
df.info()
df.describe()
df.describe(include='object')
```

Add a markdown cell after each output explaining what was observed.

### 3. Document candidate feature roles (P0)

For each column note: feature type (numerical / categorical / identifier / target).
Flag `customerID` as identifier (drop before modeling). Flag `Churn` as target.
Flag `TotalCharges` dtype issue (stored as object — will be corrected in WI-015).

---

## CONSTRAINTS

- 🚨 `data/01-raw/` is read-only. Load only — do not write back.
- All inspection must be in `01_data_understanding.ipynb`.

---

## WHAT NOT TO DO

- ❌ Do not clean, transform, or encode data here — that is Phase 2 preprocessing WIs.
- ❌ Do not save any output file from this notebook.

---

## WHAT TO DO

- ✅ Add markdown interpretation after each inspection cell.
- ✅ Note the `TotalCharges` dtype anomaly for WI-015.
- ✅ Commit notebook with `feat: add data loading and inspection`.

---

## DEFINITION OF DONE

- [x] Dataset loads without errors
- [x] Dataset shape expectation `~(7043, 21)` satisfied
- [x] `shape`, `head`, `info`, `describe` all present with markdown interpretation
- [x] Feature roles documented (numerical / categorical / identifier / target)
- [x] `TotalCharges` dtype anomaly noted
- [x] Notebook committed and valid JSON

---

## STRICT CLOSURE VERIFICATION (22-May-2026)

- [x] Confirm `notebooks/01_data_understanding.ipynb` loads data from `data/01-raw/`.
- [x] Confirm notebook includes `shape`, `head`, `info`, `describe`, `columns`, and `dtype` inspection.
- [x] Confirm feature-role review is included.
- [x] Confirm raw data is not modified.
- [x] Confirm this section runs without hidden state.
- [x] Add `**Status:** Done` only after all checks pass.

### Validation Summary

- Notebook loads data and includes shape/head/columns/dtypes plus feature-role notes.
- `df.info()` added; `df.describe(include='object')` added; markdown interpretations added after each inspection cell.
- Bug fixed: `df["CustomerID"]` → `df["customerID"]` in duplicate check cell.
- Bug fixed: `df['Senior Citizen']` → `df['SeniorCitizen']` in dtype review cell.
- Kernel restarted and run from top to bottom: clean execution, no errors, no hidden state.
- Validated: notebook JSON OK, `data/01-raw/` untouched, shape confirmed `(7043, 21)`.
