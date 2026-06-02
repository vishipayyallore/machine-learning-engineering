# WI-011 — Data Dictionary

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

Build a complete data dictionary in `notebooks/01_data_understanding.ipynb` and export it
as a separate Excel deliverable in `reports/`. This is a critical academic deliverable.

---

## TASKS

### 1. Build data dictionary table (P0)

For every column in the dataset, document:

| Column | Meaning | Type | Role | Notes |
| --- | --- | --- | --- | --- |
| customerID | Unique customer identifier | String | Identifier | Drop before modeling |
| tenure | Months customer has stayed | Numeric | Feature | Key churn signal |
| ... | ... | ... | ... | ... |

Include all ~21 columns. Note data type anomalies (e.g., `TotalCharges` as object).

### 2. Add business interpretation column (P0)

For each feature, add a one-sentence business interpretation:
> `Contract` — Contract type (month-to-month, one year, two year). Month-to-month
> customers typically show higher churn probability due to lower switching costs.

### 3. Export to `reports/` (P1)

Save the data dictionary as `reports/data-dictionary.xlsx`.

---

## CONSTRAINTS

- 🚨 Do not modify `data/01-raw/` to produce this output.
- This must be in `01_data_understanding.ipynb` and also exported to `reports/`.

---

## WHAT NOT TO DO

- ❌ Do not skip columns — document every column.
- ❌ Do not list types without business interpretation.

---

## WHAT TO DO

- ✅ Document all ~21 columns with meaning, type, role, and business interpretation.
- ✅ Export to `reports/data-dictionary.xlsx`.
- ✅ Commit with `feat: add data dictionary`.

---

## DEFINITION OF DONE

- [x] All columns documented in the notebook
- [x] Business interpretation present for every column
- [x] `reports/data-dictionary.xlsx` exported
- [x] Notebook committed and valid JSON

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm `notebooks/01_data_understanding.ipynb` contains the complete data dictionary coverage.
- [x] Confirm exactly 21 features are documented in `reports/data-dictionary.xlsx`.
- [x] Confirm dictionary columns include `Column`, `Meaning`, `Type`, `Role`, and `Notes`.
- [x] Confirm `data/01-raw/` remains unmodified while preparing dictionary outputs.
- [x] Confirm notebook JSON remains valid and loadable.
- [x] Add `**Status:** Done` only after all checks pass.

### Validation Summary

- `reports/data-dictionary.xlsx` exists with **21 rows** and **21 unique `Column` values**.
- Dictionary schema includes: `Column`, `Meaning`, `Type`, `Role`, `Notes`.
- Raw workbook remains available at `data/01-raw/Telco_customer_churn.xlsx` with shape `(7043, 21)`.
- Notebook JSON validation passes for all notebooks, including `01_data_understanding.ipynb`.
