# WI-025 — Service Count Feature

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

Engineer a `TotalServices` feature in `notebooks/03_feature_engineering.ipynb` by counting
the number of add-on services each customer subscribes to. This is a strong engagement signal.

---

## TASKS

### 1. Identify service columns (P0)

Services to count (value = 'Yes'):
`PhoneService`, `MultipleLines`, `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`,
`TechSupport`, `StreamingTV`, `StreamingMovies`

### 2. Create `TotalServices` (P0)

```python
service_cols = [
    'PhoneService', 'MultipleLines', 'OnlineSecurity', 'OnlineBackup',
    'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies'
]
df['TotalServices'] = df[service_cols].apply(lambda x: (x == 'Yes').sum(), axis=1)
print(df['TotalServices'].value_counts().sort_index())
```

### 3. Validate churn signal (P0)

```python
df.groupby('TotalServices')['Churn'].mean().plot(kind='bar')
plt.title('Churn Rate by Total Services Subscribed')
```

Interpret: customers with fewer services show lower engagement and higher churn risk.

### 4. Document rationale (P1)

Explain why this feature is expected to have predictive power.

---

## WHAT NOT TO DO

- ❌ Do not include `InternetService` in the count — it is already a standalone feature.
- ❌ Do not apply encoding here.

---

## WHAT TO DO

- ✅ Create `TotalServices` using the 8 service columns.
- ✅ Validate churn signal with a grouped bar chart.
- ✅ Commit with `feat: total services count feature`.

---

## STATUS

**Status:** `src/` implementation complete. Notebook integration pending Phase 3.

- `add_total_services_count()` implemented in `src/feature_engineering/features.py`.
- Counts any column value that is not `'No'`, covering the 8 specified service columns.
- Column name in `src/` is `total_services`; notebook should use `TotalServices` per WI spec.

## DEFINITION OF DONE

- [x] `TotalServices` function created in `src/feature_engineering/features.py` (range 0–8)
- [ ] `TotalServices` column created in notebook `03_feature_engineering.ipynb`
- [ ] Churn rate by services count visualized
- [ ] Business rationale documented
- [ ] Notebook committed
