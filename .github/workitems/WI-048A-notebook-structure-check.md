# WI-048A — Final Notebook Structure Check

**Phase:** 5 (18-Jun-2026 to 24-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 32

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

Validate that `notebooks/final_consolidated.ipynb` contains all 12 ML-workflow
notebook sections in the correct order, runs clean end-to-end, and all output figures
are saved. This is the pre-Phase-6 structure gate — nothing moves to polish until this
passes. See the "References Decision" section below for why the notebook schema
intentionally differs from the institutional report schema.

---

## REFERENCES DECISION (intentional override)

`Project_Guidace.docx` recommends including a References section in the final notebook.
This project intentionally places all citations in `reports/final-report.md` (WI-054),
not in the consolidated notebook.

**Reason:** The notebook is an analytical workflow artifact; the report is the academic
submission document. Keeping citations in the report avoids duplicating and maintaining
them in two places, and aligns with the principle that narrative evidence belongs in the
report.

The 12-section notebook schema below is the correct schema for the **notebook**.
The institutional 12-section report schema (WI-008 / WI-048) is the correct schema for
the **report**. They are different artifacts with different structures — both are correct.

---

## TASKS

### 1. Audit section headers programmatically (P0)

Extract all markdown cells and verify the 12 required H2 headers exist in order:

```python
import json

with open("../notebooks/final_consolidated.ipynb", encoding="utf-8") as f:
    nb = json.load(f)

headers = [
    c["source"][0].strip()
    for c in nb["cells"]
    if c["cell_type"] == "markdown"
    and c["source"]
    and c["source"][0].startswith("## ")
]
print(headers)
```

Expected output (12 items in this order):
1. `## 1. Introduction and Business Context`
2. `## 2. Dataset Description`
3. `## 3. Exploratory Data Analysis`
4. `## 4. Data Preprocessing`
5. `## 5. Feature Engineering`
6. `## 6. Train-Test Split and Scaling`
7. `## 7. Baseline Model`
8. `## 8. Model Comparison`
9. `## 9. Hyperparameter Tuning`
10. `## 10. Best Model Selection`
11. `## 11. Business Interpretation`
12. `## 12. Conclusions and Recommendations`

### 2. Kernel Restart → Run All (P0)

Execute the complete notebook. The final cell must print:
`Notebook execution complete.`

Zero errors permitted. If any error occurs, fix it before marking this work item done.

### 3. Verify figures are saved (P0)

After execution, confirm these files exist in `reports/figures/`:
- `churn_distribution.png`
- `confusion_matrix_baseline.png`
- `roc_curves_all_models.png`
- At least 6 bivariate EDA charts

---

## DEFINITION OF DONE

- [ ] All 12 section headers verified in correct order
- [ ] Kernel Restart → Run All completes with zero errors
- [ ] Final cell prints `Notebook execution complete.`
- [ ] All required figures present in `reports/figures/`
- [ ] Notebook committed
