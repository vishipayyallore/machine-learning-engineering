# WI-043 — Best Model Decision

**Phase:** 4 (11-Jun-2026 to 17-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Sections 29, 30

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

Select the best model in `notebooks/05_model_evaluation.ipynb` using explicit criteria
applied in order. Document the decision with both technical and business justification.
Save the selected model and scaler to `models/`.

---

## TASKS

### 1. Apply selection criteria in order (P0)

Apply the following gates sequentially — a model must pass gate 1 before being evaluated
on gate 2:

1. **Threshold gate:** Recall ≥ 0.70 AND F1 ≥ 0.70 AND ROC-AUC ≥ 0.75
   (Section 35 of `03-execution-plan.md`).
2. **Overfitting gate:** Train-test Recall gap ≤ 0.10 (WI-042 output).
3. **Primary metric:** Among qualifying models, select the one with the highest Recall.

### 2. Write decision rationale in markdown (P0)

Structure:

```markdown
## Best Model Decision

**Selected model:** [model name] — [Experiment ID]

**Technical justification:**
- Recall: [value] (threshold ≥ 0.70 ✅)
- F1: [value] (threshold ≥ 0.70 ✅)
- ROC-AUC: [value] (threshold ≥ 0.75 ✅)
- Overfitting gap: [value] (≤ 0.10 ✅)

**Business justification:**
For churn prediction, False Negatives (missed churners) carry the highest cost — lost
revenue with no intervention opportunity. Maximizing Recall directly minimises this cost.
[Selected model] achieves the highest Recall among all qualifying models.

**Trade-offs acknowledged:**
Higher Recall may come at the cost of lower Precision — more False Positives (customers
incorrectly flagged for retention intervention). This is acceptable because the cost of
an unnecessary retention offer is far lower than the cost of a lost customer.
```

### 3. Save best model and scaler (P1)

```python
import joblib

joblib.dump(best_model, "../models/best_model.pkl")
joblib.dump(scaler, "../models/scaler.pkl")
print("Best model and scaler saved.")
```

---

## WHAT NOT TO DO

- ❌ Do not choose the model with the highest Accuracy — Recall is the primary criterion.
- ❌ Do not skip the business justification section.
- ❌ Do not select a model that fails the threshold gate even if it has the highest Recall.

---

## DEFINITION OF DONE

- [ ] Selection criteria applied explicitly in order
- [ ] Decision rationale written (technical + business + trade-offs)
- [ ] Best model saved to `models/best_model.pkl`
- [ ] Scaler saved to `models/scaler.pkl`
- [ ] Notebook committed
