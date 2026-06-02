# WI-043A — Experiment Tracking Table

**Phase:** 4 (11-Jun-2026 to 17-Jun-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 33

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

Finalize the experiment tracking table in `notebooks/05_model_evaluation.ipynb` with all
5 experiments fully populated (EXP-01 through EXP-05). This is the authoritative record
of all modeling decisions and must be self-contained and readable for the final report.

---

## TASKS

### 1. Populate the full experiment tracking table (P0)

Insert a markdown cell with the completed table — all TBD values replaced with actual
metric values from executed experiments:

```markdown
## Experiment Tracker

| Exp ID | Model | Scaling | Recall | F1 | ROC-AUC | Accuracy | Key Params | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EXP-01 | LR Baseline | StandardScaler | [actual] | [actual] | [actual] | [actual] | random_state=42, max_iter=1000 | Baseline |
| EXP-02 | Decision Tree | StandardScaler | [actual] | [actual] | [actual] | [actual] | max_depth=5 | Benchmark |
| EXP-03 | Random Forest | StandardScaler | [actual] | [actual] | [actual] | [actual] | n_estimators=100 | Benchmark |
| EXP-04 | LR Tuned | StandardScaler | [actual] | [actual] | [actual] | [actual] | Best from GridSearchCV | Tuned |
| EXP-05 | RF Tuned | StandardScaler | [actual] | [actual] | [actual] | [actual] | Best from GridSearchCV | Tuned |
```

### 2. Annotate the selected model (P0)

In the Notes column of the winning experiment row, add: **✅ SELECTED**.

### 3. Verify table appears before the best model decision cell (P0)

The experiment tracker must appear before the WI-043 decision rationale cell in notebook
order, so it supports the decision rather than following it.

---

## DEFINITION OF DONE

- [ ] All 5 experiments filled with actual metric values (no TBD remaining)
- [ ] Selected model annotated with ✅ SELECTED
- [ ] Table positioned before the best model decision cell
- [ ] Table is self-contained and readable as a standalone artifact
- [ ] Notebook committed
