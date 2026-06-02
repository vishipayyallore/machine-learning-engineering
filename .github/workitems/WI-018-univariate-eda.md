# WI-018 — Univariate EDA

**Phase:** 2 (26-May-2026 to 03-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 12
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

Produce univariate visualizations for key numerical features in
`notebooks/01_data_understanding.ipynb`. Every chart must carry a three-part interpretation.

---

## TASKS

### 1. Numerical distributions (P0)

Plot histograms with KDE for:
- `tenure`
- `MonthlyCharges`
- `TotalCharges`

```python
import matplotlib.pyplot as plt
import seaborn as sns

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for ax, col in zip(axes, ['tenure', 'MonthlyCharges', 'TotalCharges']):
    sns.histplot(df[col], kde=True, ax=ax)
    ax.set_title(col)
plt.tight_layout()
plt.savefig("../reports/figures/univariate_numerical.png", dpi=150, bbox_inches='tight')
```

### 2. Three-part interpretation for each chart (P0)

Mandatory format after every visualization:
- **Observation:** [What the distribution shows]
- **Business interpretation:** [What this means for customers]
- **ML implication:** [How this affects modeling]

### 3. `SeniorCitizen` count (P1)

```python
df['SeniorCitizen'].value_counts().plot(kind='bar')
```

---

## CONSTRAINTS

- 🚨 Every chart must have a three-part interpretation — no exceptions.
- Save all figures to `reports/figures/` with descriptive filenames.

---

## WHAT NOT TO DO

- ❌ Do not show charts without written interpretation.
- ❌ Do not over-plot — focus on the features most relevant to churn.

---

## WHAT TO DO

- ✅ Plot distributions for tenure, MonthlyCharges, TotalCharges.
- ✅ Write three-part interpretation for each.
- ✅ Save all figures.
- ✅ Commit with `feat: univariate EDA`.

---

## DEFINITION OF DONE

- [x] Histograms for all three numerical features created and saved
- [x] Three-part interpretation written for each chart
- [x] Figures saved to `reports/figures/`
- [x] Notebook committed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm `notebooks/01_data_understanding.ipynb` Section 7 contains histograms with KDE for `tenure`, `MonthlyCharges`, `TotalCharges`.
- [x] Confirm `SeniorCitizen` count plot present with interpretation.
- [x] Confirm three-part interpretation (Observation / Business interpretation / ML implication) present for each chart.
- [x] Confirm `reports/figures/univariate_numerical.png` and `reports/figures/univariate_senior_citizen.png` saved.
- [x] Confirm all plots have titles, axis labels, and legends.
- [x] Confirm `data/01-raw/` remains unmodified.
- [x] Confirm notebook JSON remains valid and loadable.

### Validation Summary

- PR #24 merged into `swamy/25may-work` on 25-May-2026 by Viswanatha Swamy.
- `notebooks/01_data_understanding.ipynb` updated with histograms + KDE for `tenure`, `MonthlyCharges`, `TotalCharges` and a `SeniorCitizen` count plot.
- Per-chart three-part interpretations (Observation / Business interpretation / ML implication) present.
- `reports/figures/univariate_numerical.png` and `reports/figures/univariate_senior_citizen.png` saved.
- Titles, axis labels, and legends explicit on all charts.
- `data/01-raw/` untouched; notebook JSON validation passes.
