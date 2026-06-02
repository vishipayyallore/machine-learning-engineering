# WI-003 — Dependencies

**Phase:** 1 (22-May-2026 to 25-May-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 5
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

Confirm all required ML and notebook dependencies are locked in `pyproject.toml` and
installable via `uv sync`. Decide on optional packages from the execution plan and validate
all `src/` imports.

---

## CURRENT STATUS

**Core packages (confirmed in pyproject.toml):**
- pandas ✅, numpy ✅, matplotlib ✅, seaborn ✅, scikit-learn ✅
- joblib ✅, openpyxl ✅

**Dev packages:** black ✅, flake8 ✅, isort ✅, jupyterlab ✅, notebook ✅, pytest ✅

**Optional packages from execution plan Section 5 — decision recorded:**
- scipy ✅ Added
- statsmodels ➖ Deferred until logistic summary output is needed
- missingno ✅ Added

---

## TASKS

### 1. Decide on optional packages (P1)

Review `03-execution-plan.md` Section 5. Recommended additions:
- `scipy` — statistical tests in EDA
- `missingno` — missing value visualizations

If adding:

```bash
uv add scipy missingno
```

`statsmodels` is lower priority — add only if needed for logistic regression summary output.

### 2. Validate `src/` imports (P0)

```bash
uv run python -c "
from src.data_preprocessing.preprocess import *
from src.feature_engineering.features import *
from src.modeling.train import *
from src.evaluation.metrics import *
print('All src imports OK')
"
```

Fix any import errors and document the root cause.

### 3. Confirm `uv.lock` is committed (P0)

```bash
git status uv.lock
```

`uv.lock` must be tracked and committed — it is the reproducibility anchor.

---

## CONSTRAINTS

- 🚨 Do not downgrade existing packages.
- 🚨 Do not add out-of-scope packages: no XGBoost, TensorFlow, PyTorch, Flask, FastAPI, MLflow.

---

## WHAT NOT TO DO

- ❌ Do not remove existing packages without explicit instruction.
- ❌ Do not add deep learning or deployment libraries.

---

## WHAT TO DO

- ✅ Add scipy and missingno if they serve the execution plan.
- ✅ Validate all `src/` imports.
- ✅ Confirm `uv.lock` is committed and up to date.
- ✅ Run `uv sync` after any `uv add` to confirm clean install.

---

## DEFINITION OF DONE

- [x] All execution-plan packages present in `pyproject.toml`
- [x] `uv sync` installs cleanly after any additions
- [x] All `src/` imports succeed
- [x] `uv.lock` is committed and current
- [x] No out-of-scope packages added

---

## STRICT CLOSURE VERIFICATION (22-May-2026)

- [x] Confirm all required execution-plan packages are present in `pyproject.toml`.
- [x] Resolve optional package decision explicitly for `scipy`, `statsmodels`, and `missingno`: either add required packages or document why each is skipped.
- [x] Run `uv sync` after any dependency change.
- [x] Validate all `src` imports:
  - [x] `src.data_preprocessing.preprocess`
  - [x] `src.feature_engineering.features`
  - [x] `src.modeling.train`
  - [x] `src.evaluation.metrics`
- [x] Confirm `uv.lock` is tracked and current.
- [x] Confirm no out-of-scope packages were added.
- [x] Add `**Status:** Done` to the WI file only after all checks pass.

### Validation Summary

- `pyproject.toml` contains required execution-plan dependencies, including `scipy` and `missingno`.
- `statsmodels` is explicitly documented as optional and not required unless logistic summary output is needed.
- `src` import validation passed for preprocessing, feature engineering, modeling, and evaluation modules.
- `uv.lock` is tracked and resolves cleanly through `uv sync`.
