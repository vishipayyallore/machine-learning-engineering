---
name: docs-verification
description: Verify markdown structure and documentation quality for Customer Churn Prediction ML. Use when auditing docs, broken links, or README accuracy.
---

# Documentation Verification — Customer Churn Prediction ML

## Verification matrix

| Concern | Source of truth | Common errors |
|--------|-----------------|---------------|
| Layout | `docs/01-repository-structure.md`, `README.md` | Missing folders; README not matching actual structure |
| README | `README.md` | Outdated status; missing sections; incorrect tech stack |
| Docs | `docs/**/*.md` | Broken relative links; stale paths |
| Notebooks (workflow) | `notebooks/01_` through `05_` | Not numbered; wrong naming convention; dirty kernel state |
| Notebook (submission) | `notebooks/final_consolidated.ipynb` | Missing; not updated through latest phase; fails Restart & Run All |
| src modules | `src/` | Wrong subfolder placement; missing type hints or docstrings |
| Data lifecycle | `data/01-raw/` vs `data/02-interim/` / `data/03-processed/` | Raw data modified; processed data in wrong folder |
| Data dictionary | `reports/data-dictionary.xlsx` | Missing; fewer than 21 features; not exported from notebook |
| Report outline | `reports/final-report-outline.md` | Missing; not updated with latest phase notes |
| Model artifacts | `models/best_model.pkl`, `models/scaler.pkl` | Missing after Phase 3; scaler fitted on wrong split |
| Reports | `reports/figures/` | Figures missing from expected location |

## Output format

Use a table: **File | Status | Issues**. Concrete paths only; offer fixes when requested.
