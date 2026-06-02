# WI-002 — Python and uv Setup

**Phase:** 1 (22-May-2026 to 25-May-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Sections 3, 4, 5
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

Verify the Python 3.12 and uv environment is reproducible. Confirm `uv sync` restores from
scratch cleanly, the interpreter pin is correct, and all package imports succeed.

---

## CONTEXT

`pyproject.toml`, `uv.lock`, and `.python-version = 3.12` are all present. This WI is
a validation pass — not a setup from scratch. Fix any issues found and document them.

---

## CURRENT STATUS

- **`pyproject.toml`:** ✅
- **`uv.lock`:** ✅
- **`.python-version` = 3.12:** ✅
- **Clean `uv sync` validated:** ❓ Needs verification
- **Jupyter kernel validated:** ❓ Needs verification

---

## TASKS

### 1. Validate clean `uv sync` (P0)

```bash
uv sync
```

Confirm: exit 0, no version conflicts, no missing packages.

### 2. Validate interpreter pin (P0)

```bash
uv run python --version
# Expected: Python 3.12.x
```

### 3. Validate package imports (P0)

```bash
uv run python -c "import pandas, numpy, matplotlib, seaborn, sklearn, joblib, openpyxl; print('All imports OK')"
```

### 4. Validate Jupyter kernel (P1)

```bash
uv run jupyter notebook --version
```

Confirm the kernel uses the `.venv` interpreter, not the system Python.

---

## CONSTRAINTS

- 🚨 Do not downgrade any package in `pyproject.toml`.
- 🚨 Use `uv add` / `uv sync` only — not `pip install` directly.
- **Python version:** 3.12 only.

---

## WHAT NOT TO DO

- ❌ Do not modify `pyproject.toml` to remove or change versions.
- ❌ Do not commit `.venv/` to the repository.
- ❌ Do not add packages outside the execution plan scope without approval.

---

## WHAT TO DO

- ✅ Run `uv sync` and confirm success.
- ✅ Run all import validation commands above.
- ✅ Document any failure with the exact error and proposed fix.
- ✅ Commit any required fixes with `chore:` prefix.

---

## VALIDATION COMMANDS

```bash
uv sync
uv run python --version
uv run python -c "import pandas, numpy, matplotlib, seaborn, sklearn, joblib, openpyxl; print('OK')"
uv run jupyter notebook --version
git status
```

---

## DEFINITION OF DONE

- [x] `uv sync` completes with exit 0
- [x] `python --version` returns Python 3.12.x
- [x] All package imports succeed
- [x] `.venv/` is not tracked by git
- [x] Jupyter launches without errors

---

## STRICT CLOSURE VERIFICATION (22-May-2026)

- [x] Run `uv sync` and confirm exit 0.
- [x] Run `uv run python --version` and confirm Python 3.12.x.
- [x] Run package import validation for `pandas`, `numpy`, `matplotlib`, `seaborn`, `sklearn`, `joblib`, and `openpyxl`.
- [x] Run `uv run jupyter notebook --version` and confirm Jupyter is available.
- [x] Confirm `.venv/` is not tracked by git.
- [x] Add `**Status:** Done` to the WI file only after all checks pass.

### Validation Summary

- `uv sync` succeeded.
- `uv run python --version` reports `Python 3.12.10`.
- Package import validation passed.
- Jupyter command is available, reports notebook version `7.5.6`, and launches from the workspace `.venv` without errors.
