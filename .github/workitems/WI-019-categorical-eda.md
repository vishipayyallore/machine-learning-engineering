# WI-019 — Categorical EDA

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

Analyze the distribution and churn relationship of key categorical features in
`notebooks/01_data_understanding.ipynb`. Focus on Contract, InternetService, and
PaymentMethod as these carry strong business signals.

---

## TASKS

### 1. Contract type distribution (P0)

```python
df['Contract'].value_counts().plot(kind='bar')
```

Three-part interpretation: Month-to-month dominates — high churn risk population.

### 2. Internet service distribution (P0)

```python
df['InternetService'].value_counts().plot(kind='bar')
```

### 3. Payment method distribution (P1)

```python
df['PaymentMethod'].value_counts().plot(kind='bar')
```

### 4. Additional categorical features (P1)

Include at least 2 more from: `PhoneService`, `MultipleLines`, `OnlineSecurity`,
`TechSupport`, `StreamingTV`, `PaperlessBilling`.

### 5. Three-part interpretation for each chart (P0)

Every chart must have:
- **Observation:** Counts / proportions
- **Business interpretation:** Customer segment meaning
- **ML implication:** Encoding strategy and expected predictive value

---

## CONSTRAINTS

- 🚨 Minimum 5 categorical features analyzed.
- 🚨 Every chart must have a three-part interpretation.
- Save all figures to `reports/figures/`.

---

## WHAT NOT TO DO

- ❌ Do not encode features here — encoding is in Phase 3 (WI-029).
- ❌ Do not show value counts without a chart.

---

## WHAT TO DO

- ✅ Analyze Contract, InternetService, PaymentMethod + 2 more.
- ✅ Write three-part interpretation for each.
- ✅ Save figures.
- ✅ Commit with `feat: categorical EDA`.

---

## DEFINITION OF DONE

- [x] At least 5 categorical features analyzed with charts
- [x] Three-part interpretation written for each
- [x] Contract type highlighted as key churn signal
- [x] Figures saved to `reports/figures/`
- [x] Notebook committed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm `notebooks/01_data_understanding.ipynb` contains categorical EDA section covering `Contract`, `InternetService`, `PaymentMethod`, `PhoneService`, `TechSupport` (≥ 5 features).
- [x] Confirm distribution chart and churn-rate-by-category chart present per feature.
- [x] Confirm three-part interpretation (Observation / Business interpretation / ML implication) present for each chart.
- [x] Confirm `Contract` explicitly highlighted as dominant churn signal.
- [x] Confirm figures saved to `reports/figures/` with descriptive filenames.
- [x] Confirm no feature encoding performed (deferred to Phase 3 WI-029).
- [x] Confirm `data/01-raw/` remains unmodified.
- [x] Confirm notebook JSON remains valid and loadable.

### Validation Summary

- PR #26 merged into `swamy/25may-work` on 25-May-2026 by Viswanatha Swamy.
- `notebooks/01_data_understanding.ipynb` updated with categorical EDA for 5 features: `Contract`, `InternetService`, `PaymentMethod`, `PhoneService`, `TechSupport`.
- Side-by-side distribution + churn-rate charts per feature with three-part interpretations.
- Figures exported: `categorical_eda_contract.png`, `categorical_eda_internetservice.png`, `categorical_eda_paymentmethod.png`, `categorical_eda_phoneservice.png`, `categorical_eda_techsupport.png`.
- No encoding applied; `data/01-raw/` untouched; notebook JSON validation passes.
