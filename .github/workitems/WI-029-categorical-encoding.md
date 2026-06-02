# WI-029 — Categorical Encoding

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 14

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

Apply a consistent encoding strategy to all categorical features in
`notebooks/03_feature_engineering.ipynb`. Document every encoding decision and
drop `customerID` before modeling.

---

## TASKS

### 1. Identify columns to encode (P0)

```python
categorical_cols = df.select_dtypes(include='object').columns.tolist()
print(categorical_cols)
```

Exclude: `customerID` (drop), `Churn` (already encoded in WI-016).

### 2. Drop `customerID` (P0)

```python
df = df.drop(columns=['customerID'])
```

`customerID` is an identifier — never a model feature.

### 3. Apply one-hot encoding (P0)

```python
df_encoded = pd.get_dummies(df, drop_first=True)
print(df_encoded.shape)
print(df_encoded.dtypes.value_counts())
```

Use `drop_first=True` to avoid multicollinearity (dummy variable trap).

### 4. Document encoding decisions (P0)

For each categorical column: name, number of categories, encoding result, and why
`drop_first` was applied.

---

## CONSTRAINTS

- 🚨 Data leakage rule: in the modeling phase (WI-030 onwards), fit encoders on training
  data only. At this exploratory stage, `pd.get_dummies` on the full dataset is acceptable
  for EDA purposes. Flag this clearly in the notebook.
- `TenureGroup` (from WI-024) must also be encoded.

---

## WHAT NOT TO DO

- ❌ Do not encode `customerID` — drop it.
- ❌ Do not encode `Churn` — it was already handled in WI-016.
- ❌ Do not use `LabelEncoder` for multi-class features — use one-hot encoding.

---

## WHAT TO DO

- ✅ Drop `customerID`.
- ✅ Apply `pd.get_dummies(drop_first=True)`.
- ✅ Confirm resulting DataFrame is fully numeric.
- ✅ Commit with `feat: categorical encoding`.

---

## DEFINITION OF DONE

- [ ] `customerID` dropped
- [ ] All categorical columns encoded
- [ ] Resulting DataFrame is fully numeric
- [ ] Encoding decisions documented
- [ ] Data leakage caveat noted
- [ ] Notebook committed
