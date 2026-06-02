# WI-029A — Outlier Handling Decision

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

Review numerical features for outliers in `notebooks/03_feature_engineering.ipynb`.
Document the treatment decision or justify why no outlier handling is required.

---

## TASKS

### 1. IQR-based outlier check (P0)

```python
for col in ['tenure', 'MonthlyCharges', 'TotalCharges', 'AvgMonthlyRevenue']:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    outliers = df[(df[col] < Q1 - 1.5 * IQR) | (df[col] > Q3 + 1.5 * IQR)]
    print(f"{col}: {len(outliers)} outliers ({len(outliers)/len(df)*100:.1f}%)")
```

### 2. Box plots (P1)

```python
df[['tenure', 'MonthlyCharges', 'TotalCharges']].plot(kind='box', subplots=True, figsize=(12, 4))
```

### 3. Document and justify decision (P0)

For each column, write a markdown decision cell:
- Are outliers present?
- Are they legitimate business values or data errors?
- Treatment: cap, remove, or leave (with justification).

For the Telco dataset, most extreme values are legitimate (long-tenure high-value customers)
and should be retained. Document this if confirmed.

---

## WHAT NOT TO DO

- ❌ Do not aggressively remove outliers without business justification.
- ❌ Do not skip this step — document "no action needed" if that is the conclusion.

---

## WHAT TO DO

- ✅ Run IQR check on all numerical features.
- ✅ Plot box plots.
- ✅ Write a justified decision for each column.
- ✅ Commit with `feat: outlier handling decision`.

---

## DEFINITION OF DONE

- [ ] IQR check run for all numerical features
- [ ] Box plots produced
- [ ] Written decision (treat or justify no-action) for each column
- [ ] Notebook committed
