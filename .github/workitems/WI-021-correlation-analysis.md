# WI-021 — Correlation Analysis

**Phase:** 2 (26-May-2026 to 03-Jun-2026)
**Priority:** P1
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

Produce a correlation heatmap for numerical features in `notebooks/01_data_understanding.ipynb`
and interpret the key relationships and caveats.

---

## TASKS

### 1. Correlation heatmap (P0)

```python
numeric_cols = df.select_dtypes(include='number').columns
corr = df[numeric_cols].corr()

plt.figure(figsize=(10, 8))
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0)
plt.title('Correlation Matrix — Numerical Features')
plt.tight_layout()
plt.savefig("../reports/figures/correlation_heatmap.png", dpi=150, bbox_inches='tight')
```

### 2. Identify top correlations with Churn (P0)

```python
corr['Churn'].sort_values(ascending=False)
```

Document the top 3 positive and top 3 negative correlations with `Churn`.

### 3. Write interpretation and caveats (P0)

- Which features correlate most strongly with churn?
- Note multicollinearity risk: `tenure` and `TotalCharges` will be highly correlated.
- Caveat: correlation only captures linear relationships. Categorical features are not
  included here — bivariate plots (WI-020) cover those.

---

## WHAT NOT TO DO

- ❌ Do not use correlation to make final feature selection decisions here.
- ❌ Do not include `customerID` in the heatmap.

---

## WHAT TO DO

- ✅ Produce the heatmap and save it.
- ✅ Identify top correlations with `Churn`.
- ✅ Write interpretation with multicollinearity caveat.
- ✅ Commit with `feat: correlation analysis`.

---

## DEFINITION OF DONE

- [x] Correlation heatmap created and saved
- [x] Top correlations with `Churn` documented
- [x] Multicollinearity caveat noted
- [x] Interpretation written
- [x] Notebook committed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm `notebooks/01_data_understanding.ipynb` Section 9 contains an annotated Pearson correlation heatmap for all numeric features.
- [x] Confirm `reports/figures/correlation_heatmap.png` saved at `dpi=150`.
- [x] Confirm top 3 positive and top 3 negative correlations with `Churn` explicitly printed and documented (`MonthlyCharges` ≈ 0.193, `SeniorCitizen` ≈ 0.151 positive; `tenure` ≈ -0.354, `TotalCharges` ≈ -0.199 negative).
- [x] Confirm `tenure` ↔ `TotalCharges` multicollinearity caveat (≈ 0.83) noted.
- [x] Confirm three-part interpretation (Observation / Business interpretation / ML implication) present.
- [x] Confirm `customerID` excluded from the heatmap.
- [x] Confirm correlation not used for final feature selection (deferred to WI-029B).
- [x] Confirm `final_consolidated.ipynb` reference updated to `correlation_heatmap.png`.
- [x] Confirm `data/01-raw/` remains unmodified.
- [x] Confirm notebook JSON remains valid and loadable.

### Validation Summary

- PR #30 merged into `swamy/25may-work` on 25-May-2026 by Viswanatha Swamy.
- `notebooks/01_data_understanding.ipynb` Section 9 updated: annotated Pearson heatmap (10×8 figure, `dpi=150`), top 3 positive correlations with Churn (`MonthlyCharges` 0.193, `SeniorCitizen` 0.151) and top 3 negative (`tenure` -0.354, `TotalCharges` -0.199) explicitly printed.
- `tenure` ↔ `TotalCharges` multicollinearity caveat (≈ 0.83) documented.
- Three-part interpretation (Observation / Business interpretation / ML implication) present with linear-relationship caveat for categorical features.
- Figure exported: `reports/figures/correlation_heatmap.png`; `final_consolidated.ipynb` reference updated accordingly.
- `customerID` excluded; no feature selection performed; `data/01-raw/` untouched; notebook JSON validation passes.
