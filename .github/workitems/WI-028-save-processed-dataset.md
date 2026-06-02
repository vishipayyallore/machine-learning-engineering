# WI-028 — Save Processed Dataset

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 11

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

Save the **fully encoded, model-ready** dataset to `data/03-processed/` as the canonical
input for `04_model_building.ipynb` and `05_model_evaluation.ipynb`.

**Sequencing rule:** this save step must run **after WI-029 (Categorical Encoding)** completes.
The file written to disk must contain the one-hot encoded columns (`df_encoded`), not the
pre-encoding DataFrame. WI-033 loads this file as the starting point for evaluation — it must
be fully numeric with no object-typed columns remaining.

---

## TASKS

### 1. Confirm all engineered and encoded features are present (P0)

Before saving, verify the DataFrame is `df_encoded` (output of WI-029) and contains:
- `TenureGroup_*` one-hot columns (WI-024 → WI-029)
- `TotalServices` (WI-025)
- `AvgMonthlyRevenue` (WI-026)
- `ContractRisk` (WI-027)
- No remaining object-typed columns (encoding is complete)

```python
assert df_encoded.select_dtypes(include='object').empty, "Object columns remain — encoding incomplete"
print("Column count:", df_encoded.shape[1])
```

### 2. Save to `data/03-processed/` (P0)

```python
from pathlib import Path

DATA_PROCESSED = Path("../data/03-processed")
DATA_PROCESSED.mkdir(parents=True, exist_ok=True)

df_encoded.to_csv(DATA_PROCESSED / "telco_features.csv", index=False)
print(f"Saved: {df_encoded.shape}")
```

### 3. Verify load-back (P0)

```python
df_check = pd.read_csv(DATA_PROCESSED / "telco_features.csv")
assert df_check.shape == df_encoded.shape, "Shape mismatch after save/load"
print("Load-back OK:", df_check.shape)
```

### 4. Document contents (P1)

Markdown cell listing: source, features added, encoding applied, row/column count, and
intended consumers (`04_model_building.ipynb` and `05_model_evaluation.ipynb`).

---

## CONSTRAINTS

- 🚨 `data/01-raw/` is read-only — save to `data/03-processed/` only.

---

## DEFINITION OF DONE

- [ ] Encoding complete — no object-typed columns in saved file
- [ ] All 4 engineered features present in saved file
- [ ] `data/03-processed/telco_features.csv` saved (from `df_encoded`, post WI-029)
- [ ] Load-back assertion passes
- [ ] Contents documented in markdown
- [ ] Notebook committed
