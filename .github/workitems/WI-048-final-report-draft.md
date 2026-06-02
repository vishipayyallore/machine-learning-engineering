# WI-048 — Final Report Draft

**Phase:** 5 (18-Jun-2026 to 24-Jun-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 34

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

Draft `reports/final-report.md` using the outline created in WI-008. Populate all 12
sections with actual results from `notebooks/final_consolidated.ipynb`. No placeholders
or TBD text at submission.

---

## TASKS

### 1. Populate all 12 institutional sections with actual results (P0)

The report structure follows `reports/final-report-outline.md` (created in WI-008),
which uses the 12 sections from the institutional guidance document. Map notebook
content to each institutional section:

| Institutional Report Section | Source Content |
| --- | --- |
| 1. Problem Statement and Objective | Business problem, ML framing, project scope |
| 2. Dataset Description | IBM Telco, 7043 rows, 21 features, class imbalance |
| 3. Dataset Loading | Data loading code, shape, dtypes, head() output |
| 4. Data Inspection | Missing values, duplicates, TotalCharges blank-string fix |
| 5. Data Preparation and Feature Engineering | Encoding, 4 engineered features, rationale |
| 6. Exploratory Data Analysis | 3–4 key findings with chart references (file paths) |
| 7. Model Construction | EXP-01 LR baseline + EXP-02/03 benchmarks |
| 8. Hyperparameter Tuning | Best params for EXP-04 and EXP-05 from GridSearchCV |
| 9. Evaluation Metrics | Full experiment tracker table (EXP-01 to EXP-05) |
| 10. Interpretation and Discussion | Churn drivers, model limitations, business insights |
| 11. Conclusion | Outcomes vs Section 35 thresholds, key findings summary |
| 12. References | Dataset, libraries, institutional guide |

### 2. Include figure references (P0)

Reference all key figures using relative paths:

```markdown
![Confusion Matrix](../reports/figures/confusion_matrix_baseline.png)
![ROC Curves](../reports/figures/roc_curves_all_models.png)
```

### 3. Keep each section ≤ 300 words (P0)

Concise, evidence-backed academic writing. No padding.

---

## DEFINITION OF DONE

- [ ] All 12 sections populated with actual results
- [ ] Experiment tracker table embedded
- [ ] Figure references included
- [ ] No TBD or placeholder text
- [ ] Each section ≤ 300 words
- [ ] Report committed to `reports/final-report.md`
