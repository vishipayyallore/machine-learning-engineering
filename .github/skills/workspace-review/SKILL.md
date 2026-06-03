---
name: workspace-review
description: Comprehensive workspace review for Customer Churn Prediction ML — structure, data governance, CI, notebook quality, and src module standards.
---

# Workspace Review — Customer Churn Prediction ML

## Protocol

1. Read `.github/copilot-instructions.md` (data governance, notebook standards, `data/01-raw/` read-only).
2. Compare the tree to `docs/01-repository-structure.md` and `README.md`.
3. Python: `uv sync` at repo root; `uv run …` per `pyproject.toml` / CI.
4. **Data governance:** `data/01-raw/` is read-only — no modifications allowed.
5. **Notebook quality:** numbered correctly (`01_` through `05_` and `99_`); markdown concept cells before code; reproducible seeds; clean kernel runs.
6. **src modules:** each subfolder (`data_preprocessing/`, `feature_engineering/`, `modeling/`, `evaluation/`) contains focused, typed, documented Python modules.
7. **Submission artifacts:** confirm `reports/data-dictionary.xlsx` (21 features), `reports/final-report-outline.md`, and `notebooks/final_consolidated.ipynb` exist and are current.
8. **Submission package quality:** for any folder under `submissions/`, verify it is self-contained (all referenced files local) and that student-facing artifacts do not include internal `WI-xxx` references.
9. **Model artifacts:** after Phase 3, confirm `models/best_model.pkl` and `models/scaler.pkl` are present.
10. Run the **ci-checks** skill (Python + notebook JSON + markdownlint + optional Lychee).
11. Optionally run **docs-verification**.
12. **Skills parity:** `.github/skills/**` ↔ `.cursor/skills/**` byte-identical.
13. **Agents parity:** `.github/agents/**` ↔ `.cursor/agents/**` byte-identical.

## Output

Critical / Major / Minor findings; CI summary; doc accuracy notes.

**Governance integrity (primary):** do not bulk-edit copilot, rules, skills, or agents without commits and mirror-safe diffs.
