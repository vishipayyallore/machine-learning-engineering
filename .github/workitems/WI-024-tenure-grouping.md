# WI-024 — Tenure Grouping

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P0
**Status:** Done
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 13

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

Create a `TenureGroup` feature in `notebooks/03_feature_engineering.ipynb` by binning
`tenure` into four risk-aligned buckets. Justify the bin boundaries with business reasoning.

---

## TASKS

### 1. Create tenure buckets (P0)

```python
bins = [0, 12, 24, 48, df['tenure'].max() + 1]
labels = ['0-12', '13-24', '25-48', '49+']
df['TenureGroup'] = pd.cut(df['tenure'], bins=bins, labels=labels, right=True)
print(df['TenureGroup'].value_counts())
```

### 2. Validate and visualize (P0)

```python
df['TenureGroup'].value_counts().plot(kind='bar')
```

Plot churn rate per tenure group to validate the feature captures a signal:

```python
df.groupby('TenureGroup')['Churn'].mean().plot(kind='bar')
```

### 3. Document business rationale (P0)

- 0–12 months: highest churn risk, new customer phase
- 13–24 months: transition, medium risk
- 25–48 months: established, lower risk
- 49+: loyal customers, lowest churn risk

---

## CONSTRAINTS

- 🚨 `RANDOM_STATE = 42` is not relevant here but must remain declared in the notebook.
- Use the cleaned dataset from `data/02-interim/telco_cleaned.csv` as input.

---

## WHAT NOT TO DO

- ❌ Do not modify `data/01-raw/`.
- ❌ Do not apply encoding to `TenureGroup` here — that is WI-029.

---

## WHAT TO DO

- ✅ Create `TenureGroup` with the four specified bins.
- ✅ Visualize distribution and churn rate per group.
- ✅ Write business rationale markdown.
- ✅ Commit with `feat: tenure group feature`.

---

## STATUS

**Status:** Done (02-Jun-2026)

- `add_tenure_bucket()` in `src/feature_engineering/features.py` — WI-aligned bins with `upper_edge = max(max_tenure + 1, 49)`; default column `tenure_bucket`, optional `output_col`.
- `notebooks/03_feature_engineering.ipynb` Section 3 — `TenureGroup` via `pd.cut` (cross-checked against `src/`), distribution and churn-rate charts saved to `reports/figures/`, business rationale and three-part interpretations documented. Encoding deferred to Section 5 (WI-029).

## DEFINITION OF DONE

- [x] Tenure bucket function created with correct bins (in `src/feature_engineering/features.py`)
- [x] `TenureGroup` column created in notebook `03_feature_engineering.ipynb`
- [x] Distribution and churn-rate-per-group charts present
- [x] Business rationale documented
- [x] Notebook executed end-to-end (nbconvert)
