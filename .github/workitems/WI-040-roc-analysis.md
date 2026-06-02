# WI-040 — ROC Analysis

**Phase:** 4 (11-Jun-2026 to 17-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 26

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

Plot ROC curves for all 5 experiments (EXP-01 through EXP-05) on the same axes in
`notebooks/05_model_evaluation.ipynb`. Save to `reports/figures/`. Identify the best
model by ROC-AUC.

---

## TASKS

### 1. Plot all ROC curves on one figure (P0)

```python
from sklearn.metrics import RocCurveDisplay

fig, ax = plt.subplots(figsize=(10, 6))

models = {
    'LR Baseline (EXP-01)': y_prob,
    'Decision Tree (EXP-02)': y_prob_dt,
    'Random Forest (EXP-03)': y_prob_rf,
    'LR Tuned (EXP-04)': y_prob_lr_tuned,
    'RF Tuned (EXP-05)': y_prob_rf_tuned,
}
for name, probs in models.items():
    RocCurveDisplay.from_predictions(y_test, probs, name=name, ax=ax)

ax.set_title('ROC Curves — All Models')
ax.plot([0, 1], [0, 1], 'k--', label='Random Chance')
plt.tight_layout()
plt.savefig("../reports/figures/roc_curves_all_models.png", dpi=150, bbox_inches='tight')
plt.show()
```

### 2. Markdown: identify best model by ROC-AUC (P0)

Add a markdown cell after the plot naming the model with the highest AUC and noting any
trade-offs relative to Recall rank.

---

## CONSTRAINTS

- All 5 experiments must appear on the same plot.
- Figure saved to `reports/figures/roc_curves_all_models.png`.
- Include random-chance diagonal (`k--`) for reference.

---

## DEFINITION OF DONE

- [ ] ROC curves plotted for all 5 models on one figure
- [ ] Random-chance diagonal included
- [ ] Figure saved to `reports/figures/`
- [ ] Best model by ROC-AUC identified in markdown
- [ ] Notebook committed
