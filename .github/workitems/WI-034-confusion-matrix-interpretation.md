# WI-034 — Confusion Matrix Interpretation

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 19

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

Plot and interpret the confusion matrix for the baseline model in
`notebooks/05_model_evaluation.ipynb`. Explain all four quadrants in business terms —
not just in statistical terms.

---

## TASKS

### 1. Plot confusion matrix (P0)

```python
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix

cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=['Retained', 'Churned'])
disp.plot(cmap='Blues')
plt.title('Confusion Matrix — Logistic Regression Baseline')
plt.savefig("../reports/figures/confusion_matrix_baseline.png", dpi=150, bbox_inches='tight')
```

### 2. Business interpretation of all four quadrants (P0)

Write a markdown cell explaining each cell in business terms:

| Quadrant | Label | Business Meaning |
| --- | --- | --- |
| True Positive (TP) | Predicted Churn, Actually Churned | Correctly identified at-risk customer — retention action possible |
| True Negative (TN) | Predicted Retained, Actually Retained | Correctly identified loyal customer — no intervention needed |
| False Positive (FP) | Predicted Churn, Actually Retained | Unnecessary retention spend — intervention cost with no churn |
| False Negative (FN) | Predicted Retained, Actually Churned | **Most costly** — missed churner, lost revenue, no intervention taken |

### 3. Highlight FN as highest business cost (P0)

Explicitly state: False Negatives are the most dangerous outcome for churn prediction.
This is why Recall is the primary metric.

---

## WHAT NOT TO DO

- ❌ Do not interpret the confusion matrix in pure statistical terms only.
- ❌ Do not omit the business cost analysis.

---

## DEFINITION OF DONE

- [ ] Confusion matrix plotted and saved
- [ ] All four quadrants explained in business terms
- [ ] False Negative cost highlighted
- [ ] Figure saved to `reports/figures/`
- [ ] Notebook committed
