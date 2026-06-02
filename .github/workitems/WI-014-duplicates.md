# WI-014 — Duplicates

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

Quantify and handle duplicate rows in `notebooks/02_data_preprocessing.ipynb`. Document
the keep/remove decision with a clear rationale.

---

## TASKS

### 1. Count duplicates (P0)

```python
print(f"Total rows: {len(df)}")
print(f"Duplicate rows: {df.duplicated().sum()}")
print(f"Duplicate customerIDs: {df['customerID'].duplicated().sum()}")
```

### 2. Inspect sample duplicates (P1)

```python
df[df.duplicated(keep=False)].head(10)
```

### 3. Document and execute decision (P0)

Write a markdown cell with the decision:
- If zero duplicates: document as confirmed clean.
- If duplicates found: state how many, why they likely exist, and whether to drop or keep.
  Default: `df.drop_duplicates(inplace=True)` with `keep='first'`.

---

## WHAT NOT TO DO

- ❌ Do not drop rows silently — always print the count before and after.
- ❌ Do not drop rows based on a subset of columns without clear justification.

---

## WHAT TO DO

- ✅ Count full-row duplicates and `customerID` duplicates separately.
- ✅ Document and justify the decision.
- ✅ Commit with `feat: duplicate check and handling`.

---

## DEFINITION OF DONE

- [x] Duplicate count documented
- [x] Decision (keep/remove) justified in markdown
- [x] Row count before and after documented
- [x] Notebook committed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm the `customerID`-level duplicate check is present — verified in `notebooks/01_data_understanding.ipynb` §5 (cells 22–23), executed *before* `customerID` is dropped.
- [x] Confirm the full-row duplicate check is present in both notebooks: `df.duplicated().sum()` in notebook 01 §5 (cell 22) and again in notebook 02 §4 (cell 11) after `customerID` is dropped.
- [x] Confirm notebook 02 §4 additionally checks for **duplicate feature profiles** (rows identical across all 20 modelling columns) and surfaces any conflicting-label cases for inspection.
- [x] Confirm the keep/drop decision is documented in markdown with rationale.
- [x] Confirm `data/01-raw/Telco_customer_churn.xlsx` remains byte-identical (the `References.md` documentation refresh is acknowledged in WI-001).
- [x] Confirm notebook JSON remains valid and loadable.

### Validation Summary

- **Identifier check (notebook 01 §5):** 0 fully duplicate rows; every `customerID` is unique. No rows dropped; `customerID` is excluded from modelling as an identifier-only column.
- **Feature-profile check (notebook 02 §4):** After dropping `customerID`, repeated feature profiles may appear but are retained as separate customer subscriptions; no deduplication is applied because removing them would discard legitimate observations and reduce natural variability.
- Decisions and supporting counts are printed and explained in markdown in both notebooks.
- `data/01-raw/Telco_customer_churn.xlsx` is byte-identical to placement; notebook JSON validation passes.
