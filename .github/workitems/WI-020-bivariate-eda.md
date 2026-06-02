# WI-020 — Bivariate EDA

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

Compare key features against the `Churn` outcome in `notebooks/01_data_understanding.ipynb`.
This section carries the highest academic weight — interpretation quality is critical.

---

## TASKS

### 1. Tenure vs Churn (P0)

```python
sns.boxplot(x='Churn', y='tenure', data=df)
```

Interpretation: Low-tenure customers churn more frequently — weaker long-term commitment.

### 2. Contract type vs Churn (P0)

```python
pd.crosstab(df['Contract'], df['Churn'], normalize='index').plot(kind='bar', stacked=True)
```

Interpretation: Month-to-month = significantly higher churn rate. Most important business
insight in the dataset.

### 3. Monthly Charges vs Churn (P0)

```python
sns.boxplot(x='Churn', y='MonthlyCharges', data=df)
```

### 4. Internet Service vs Churn (P0)

```python
pd.crosstab(df['InternetService'], df['Churn'], normalize='index').plot(kind='bar', stacked=True)
```

### 5. At least 2 additional bivariate comparisons (P1)

Choose from: `TechSupport`, `OnlineSecurity`, `PaperlessBilling`, `PaymentMethod`.

### 6. Three-part interpretation for every chart (P0)

Every chart: Observation + Business interpretation + ML implication.

---

## CONSTRAINTS

- 🚨 Minimum 6 bivariate comparisons.
- 🚨 Every chart must carry a three-part interpretation — this is where marks are won.
- Save all figures to `reports/figures/`.

---

## WHAT NOT TO DO

- ❌ Do not show charts without written interpretation.
- ❌ Do not compute feature importance here — that is Phase 4.

---

## WHAT TO DO

- ✅ Produce all 4 mandatory + 2 additional comparisons.
- ✅ Write three-part interpretation for each.
- ✅ Save figures.
- ✅ Commit with `feat: bivariate EDA`.

---

## DEFINITION OF DONE

- [x] At least 6 bivariate comparisons created
- [x] Three-part interpretation written for every chart
- [x] Contract vs Churn highlighted as primary business insight
- [x] Figures saved to `reports/figures/`
- [x] Notebook committed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm `notebooks/01_data_understanding.ipynb` contains bivariate EDA section with ≥ 6 comparisons vs `Churn`.
- [x] Confirm boxplots for numeric features (`tenure`, `MonthlyCharges`, `TotalCharges`) vs `Churn` present.
- [x] Confirm stacked crosstab bar charts for categorical features (`Contract`, `InternetService`) vs `Churn` present.
- [x] Confirm ≥ 2 additional bivariate comparisons (from `TechSupport`, `OnlineSecurity`, `PaperlessBilling`, `PaymentMethod`) present.
- [x] Confirm three-part interpretation (Observation / Business interpretation / ML implication) written for every chart.
- [x] Confirm `Contract` vs `Churn` explicitly highlighted as the primary business insight.
- [x] Confirm figures saved to `reports/figures/` with descriptive filenames.
- [x] Confirm no feature importance computation performed (deferred to Phase 4).
- [x] Confirm `data/01-raw/` remains unmodified.
- [x] Confirm notebook JSON remains valid and loadable.

### Validation Summary

- PR #28 merged into `swamy/25may-work` on 25-May-2026 by Viswanatha Swamy.
- `notebooks/01_data_understanding.ipynb` updated with bivariate EDA covering 6 comparisons: `tenure` vs Churn (boxplot), `Contract` vs Churn (stacked crosstab), `MonthlyCharges` vs Churn (boxplot), `InternetService` vs Churn (stacked crosstab), `TotalCharges` vs Churn (boxplot), and additional categoricals vs Churn.
- Three-part interpretations (Observation / Business interpretation / ML implication) present for every chart.
- `Contract` vs Churn explicitly called out as primary business insight (month-to-month = significantly higher churn rate).
- Figures exported: `tenure_vs_churn.png`, `contract_vs_churn.png`, `monthly_charges_vs_churn.png`, `internet_service_vs_churn.png`, `total_charges_vs_churn.png`, `additional_categoricals_vs_churn.png`.
- No feature importance computed; `data/01-raw/` untouched; notebook JSON validation passes.
