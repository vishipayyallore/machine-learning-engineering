# WI-016 — Target Encoding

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

Encode the `Churn` target column from Yes/No strings to binary integers (1/0) in
`notebooks/02_data_preprocessing.ipynb`. Verify the encoding is correct before proceeding.

---

## TASKS

### 1. Encode target (P0)

```python
df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})
print(df['Churn'].value_counts())
print(df['Churn'].dtype)
```

### 2. Verify no nulls introduced (P0)

```python
print(df['Churn'].isnull().sum())  # Must be 0
```

### 3. Document rationale in markdown (P0)

Explain: binary encoding enables scikit-learn classifiers to treat Churn as the prediction
target. 1 = churned, 0 = retained.

---

## CONSTRAINTS

- 🚨 Use `map({'Yes': 1, 'No': 0})` — do not use `LabelEncoder` for the target column as it
  may assign 0 to 'Yes' depending on sort order.

---

## WHAT NOT TO DO

- ❌ Do not encode feature columns here — only the target.
- ❌ Do not use `LabelEncoder` for `Churn`.

---

## WHAT TO DO

- ✅ Encode `Churn` with explicit mapping.
- ✅ Verify zero nulls after encoding.
- ✅ Commit with `feat: encode target variable`.

---

## DEFINITION OF DONE

- [x] `Churn` column is int64 with values 0 and 1 only
- [x] Zero nulls in `Churn` after encoding
- [x] Rationale documented in markdown
- [x] Notebook committed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm `notebooks/02_data_preprocessing.ipynb` uses `df['Churn'].map({'Yes': 1, 'No': 0})`.
- [x] Confirm `df['Churn'].dtype` shows `int64`.
- [x] Confirm `df['Churn'].value_counts()` output present.
- [x] Confirm `df['Churn'].isnull().sum()` is 0.
- [x] Confirm rationale (binary encoding for scikit-learn classifiers; 1=churned, 0=retained) documented in markdown.
- [x] Confirm `LabelEncoder` not used for `Churn`.
- [x] Confirm notebook JSON remains valid and loadable.

### Validation Summary

- `notebooks/02_data_preprocessing.ipynb` encodes `Churn` with explicit `map({'Yes': 1, 'No': 0})`.
- `Churn` dtype is `int64`; zero nulls after encoding; value counts present.
- Rationale documented in markdown; `LabelEncoder` not used.
- Notebook JSON validation passes.
