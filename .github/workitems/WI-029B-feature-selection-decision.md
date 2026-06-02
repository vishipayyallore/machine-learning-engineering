# WI-029B — Feature Selection Decision

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P1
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

Decide whether explicit feature selection is required before modeling in
`notebooks/03_feature_engineering.ipynb`. Document the decision with clear justification.
The institutional guide requires either feature selection or a justification for using all features.

---

## TASKS

### 1. Review post-encoding feature count (P0)

After WI-029 encoding, count the total number of features:

```python
print(f"Total features after encoding: {df_encoded.shape[1] - 1}")  # -1 for target
```

### 2. Check for highly correlated features (P1)

```python
corr_matrix = df_encoded.drop(columns=['Churn']).corr().abs()
upper = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
high_corr = [(col, row, upper.loc[row, col])
             for col in upper.columns
             for row in upper.index
             if upper.loc[row, col] > 0.90]
print(high_corr)
```

### 3. Document the decision (P0)

Write a markdown cell with one of:

**Option A (use all features):**
> After reviewing feature count (~20–30 post-encoding) and correlation analysis, all features
> are retained. The feature count is manageable for Logistic Regression and Random Forest.
> No high-correlation pairs exceed the 0.90 threshold that would warrant removal.

**Option B (apply selection):**
> Features X, Y, Z are dropped due to: [reason — high correlation / low variance / etc.].

---

## WHAT NOT TO DO

- ❌ Do not leave this decision undocumented — the institutional guide requires it.
- ❌ Do not apply complex selection methods (RFE, LASSO) at this stage.

---

## WHAT TO DO

- ✅ Count post-encoding features.
- ✅ Check for high-correlation pairs.
- ✅ Write the selection decision with justification.
- ✅ Commit with `feat: feature selection decision`.

---

## DEFINITION OF DONE

- [ ] Post-encoding feature count documented
- [ ] High-correlation check run
- [ ] Written decision (select or justify all-features) present
- [ ] Notebook committed
