# WI-012 — Target Distribution

**Phase:** 2 (26-May-2026 to 03-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Sections 10, 12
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

Analyze the `Churn` target column distribution in `notebooks/01_data_understanding.ipynb`.
Quantify class imbalance and document the business and ML implications.

---

## TASKS

### 1. Analyze class balance (P0)

```python
print(df['Churn'].value_counts())
print(df['Churn'].value_counts(normalize=True).round(3))
```

### 2. Visualize distribution (P0)

Plot a bar chart of churn vs non-churn counts. Save to `reports/figures/`.

### 3. Write interpretation (P0)

Mandatory three-part interpretation format (every chart in this project):
- **Observation:** What the chart shows numerically.
- **Business interpretation:** What this means for the business.
- **ML implication:** How this affects model training (e.g., class imbalance handling,
  metric priority — recall over accuracy).

---

## CONSTRAINTS

- 🚨 Metric priority rule: Recall > F1 > ROC-AUC > Accuracy for churn prediction.
  Document this rationale here — it governs all modeling decisions.

---

## WHAT NOT TO DO

- ❌ Do not apply class balancing techniques here — that decision comes in Phase 3.
- ❌ Do not show charts without the three-part interpretation.

---

## WHAT TO DO

- ✅ Quantify the imbalance ratio.
- ✅ Visualize and save the chart.
- ✅ Write the full three-part interpretation.
- ✅ Commit with `feat: add target distribution analysis`.

---

## DEFINITION OF DONE

- [x] Class balance quantified (counts + percentages)
- [x] Bar chart created and saved to `reports/figures/`
- [x] Three-part interpretation written
- [x] Metric priority rationale documented
- [x] Notebook committed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm `notebooks/01_data_understanding.ipynb` contains `value_counts()` and `value_counts(normalize=True)` outputs for `Churn`.
- [x] Confirm bar chart saved to `reports/figures/`.
- [x] Confirm three-part interpretation present (Observation / Business interpretation / ML implication).
- [x] Confirm metric priority rationale (Recall > F1 > ROC-AUC > Accuracy) documented in notebook.
- [x] Confirm no class balancing techniques applied (deferred to Phase 3).
- [x] Confirm notebook JSON remains valid and loadable.
- [x] Add `**Status:** Done` only after all checks pass.

### Validation Summary

- `notebooks/01_data_understanding.ipynb` contains target distribution analysis with class counts and normalized percentages (~26% churn, ~74% non-churn).
- Bar chart saved to `reports/figures/`.
- Three-part interpretation (Observation / Business interpretation / ML implication) present.
- Metric priority rationale documented; recall prioritized over accuracy for churn prediction.
- Notebook JSON validation passes.
