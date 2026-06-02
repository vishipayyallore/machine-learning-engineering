# WI-007 — README Baseline

**Phase:** 1 (22-May-2026 to 25-May-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Sections 3, 25, 29
**Status:** Done

---

## Mission

Create or complete `README.md` so it clearly describes the project, dataset, workflow, tech stack, setup, and evaluation approach while preserving the Swamy-only personal-project framing.

---

## Definition of Done

- [x] README covers the required baseline sections.
- [x] Project title and customer churn problem statement are present.
- [x] Business objective is present.
- [x] Dataset section for IBM Telco Customer Churn is present.
- [x] Dataset source link is present.
- [x] Dataset description aligns with the current raw workbook and repository docs.
- [x] Workflow matches the notebook sequence:
  - [x] `01_data_understanding.ipynb`
  - [x] `02_data_preprocessing.ipynb`
  - [x] `03_feature_engineering.ipynb`
  - [x] `04_model_building.ipynb`
  - [x] `05_model_evaluation.ipynb`
  - [x] `final_consolidated.ipynb` identified as a later consolidation notebook
- [x] Tech stack matches Section 3 of `docs/requirements/03-execution-plan.md`.
- [x] Repository structure section points to `docs/01-repository-structure.md`.
- [x] Setup instructions use PowerShell-first `uv sync` and Jupyter commands.
- [x] Evaluation metrics include Recall, F1, ROC-AUC, and Accuracy with recall-first rationale.
- [x] Current status reflects the repository state.
- [x] Author section includes Swamy PKV / Viswanatha Swamy P K.
- [x] References section is present.

---

## Constraints Satisfied

- [x] README preserves Swamy-only personal project framing.
- [x] README does not imply a general audience, team collaboration, or public tutorial usage.
- [x] README does not add deployment, API, dashboard, MLOps, XGBoost, LightGBM, ANN, or SHAP commitments.
- [x] README remains concise, academic, and aligned with the current implementation state.

---

## Strict Closure Verification

- [x] `README.md` content aligns with `docs/requirements/03-execution-plan.md`, `CLAUDE.md`, and `.cursor/rules/swamy_personal_learning_only.mdc`.
- [x] Swamy-only framing is explicit in `README.md`.
- [x] PowerShell-first setup wording is present.
- [x] `README.md` passes markdown lint.
- [x] `README.md` has no stale `Machine Learning Algorithms from Scratch` references.
- [x] `README.md` has no stale `data/raw/` or `data/processed/` path references.
- [x] `README.md` has no conflicting `students`, `learners`, `template`, `tutorial`, or `contributors` wording.
- [x] Tracker status is updated to match verified closure.

### Validation Summary

- `npx --yes markdownlint-cli2 "README.md"` ✅
- `rg "Machine Learning Algorithms from Scratch|ml-algorithms-from-scratch|data/raw/|data/processed/|students|learners|template|tutorial|contributors" README.md` ✅
- `git diff --check` ✅
- `git status --short --branch --untracked-files=all` ✅
