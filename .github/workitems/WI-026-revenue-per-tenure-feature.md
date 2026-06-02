# WI-026 — Revenue Per Tenure Feature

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

Engineer an `AvgMonthlyRevenue` feature (`TotalCharges / tenure`) in
`notebooks/03_feature_engineering.ipynb` with safe divide-by-zero handling for
new customers (tenure = 0).

---

## TASKS

### 1. Create the feature with safe division (P0)

```python
df['AvgMonthlyRevenue'] = df.apply(
    lambda row: row['TotalCharges'] / row['tenure'] if row['tenure'] > 0 else row['MonthlyCharges'],
    axis=1
)
print(df['AvgMonthlyRevenue'].describe())
print(df['AvgMonthlyRevenue'].isnull().sum())  # Must be 0
```

For tenure = 0, fall back to `MonthlyCharges` as the best available proxy.

### 2. Validate no NaN or infinite values (P0)

```python
import numpy as np
print(df['AvgMonthlyRevenue'].isnull().sum())
print(np.isinf(df['AvgMonthlyRevenue']).sum())
```

### 3. Visualize distribution and churn signal (P1)

```python
sns.boxplot(x='Churn', y='AvgMonthlyRevenue', data=df)
```

### 4. Document rationale (P1)

This feature normalizes revenue for tenure length — useful for comparing new vs established
customers on an equal footing.

---

## WHAT NOT TO DO

- ❌ Do not use simple `df['TotalCharges'] / df['tenure']` without handling tenure = 0.
- ❌ Do not drop rows where tenure = 0.

---

## WHAT TO DO

- ✅ Implement safe division with fallback to `MonthlyCharges`.
- ✅ Validate zero NaN and infinite values.
- ✅ Commit with `feat: avg monthly revenue feature`.

---

## DEFINITION OF DONE

- [ ] `AvgMonthlyRevenue` created with no NaN or infinite values
- [ ] Divide-by-zero handled explicitly
- [ ] Churn signal visualized
- [ ] Fallback logic documented in markdown
- [ ] Notebook committed
