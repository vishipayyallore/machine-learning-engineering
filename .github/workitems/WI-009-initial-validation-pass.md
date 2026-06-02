# WI-009 — Initial Validation Pass

**Phase:** 1 (22-May-2026 to 25-May-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 32, `CLAUDE.md` CI section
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

Run the full CI validation suite locally and confirm everything passes. This is the Phase 1
exit gate — the project does not advance to Phase 2 until all P0 checks are green.

---

## TASKS

### 1. Python lint (P0)

```bash
uv run isort --check-only --diff src/
uv run black --check --line-length 127 --target-version py312 src/
uv run flake8 src/ --count --select=E9,F63,F7,F82 --show-source --statistics
uv run flake8 src/ --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
```

Fix every error. Do not suppress with `# noqa` without justification.

### 2. Notebook JSON validation (P0)

```bash
uv run python -c "import json,glob; [json.load(open(p,encoding='utf-8')) for p in glob.glob('notebooks/**/*.ipynb', recursive=True)]"
```

### 3. Test suite (P0)

```bash
uv run pytest tests/ -q
```

Report: passed / failed / skipped. Fix all failures before proceeding.

### 4. Markdown lint (P1)

```bash
npx --yes markdownlint-cli2 "README.md" "docs/**/*.md"
```

### 5. Notebook path validation (P1)

Verify notebook relative paths resolve correctly from the `notebooks/` directory:

```python
# Run from inside a notebook cell
import pandas as pd
from pathlib import Path
df = pd.read_excel(Path("../data/01-raw/Telco_customer_churn.xlsx"))
print(df.shape)  # Should print (7043, 21)
```

---

## CONSTRAINTS

- 🚨 All P0 checks must pass before this WI is marked Done.
- 🚨 Do not skip hooks or use `--no-verify`.
- 🚨 Do not mark Done if pytest has failures.

---

## WHAT NOT TO DO

- ❌ Do not add `# noqa` suppressions without a documented reason.
- ❌ Do not commit a broken state to advance to Phase 2.

---

## WHAT TO DO

- ✅ Fix every lint and import error found.
- ✅ Document any test failure with root cause and fix.
- ✅ Commit all fixes with `chore:` prefix.

---

## VALIDATION COMMANDS

```bash
uv run isort --check-only --diff src/
uv run black --check --line-length 127 --target-version py312 src/
uv run flake8 src/ --count --select=E9,F63,F7,F82 --show-source --statistics
uv run python -c "import json,glob; [json.load(open(p,encoding='utf-8')) for p in glob.glob('notebooks/**/*.ipynb', recursive=True)]"
uv run pytest tests/ -q
npx --yes markdownlint-cli2 "README.md" "docs/**/*.md"
```

---

## DEFINITION OF DONE

- [x] `isort` check passes
- [x] `black` check passes
- [x] `flake8` P0 errors = 0
- [x] Notebook JSON valid
- [x] `pytest` passes with 0 failures (15 passed)
- [x] Markdown lint passes
- [x] All notebook paths resolve correctly
- [x] Working tree clean and pushed

---

## STRICT CLOSURE VERIFICATION (22-May-2026)

- [x] Run CI-aligned Python formatting/lint checks for `src/`.
- [x] Run recursive notebook JSON parse.
- [x] Run markdownlint for README/docs/work-item docs.
- [x] Confirm no unexpected dirty working tree remains.
- [x] Document exact commands and results.
- [x] Add `**Status:** Done` only after all checks pass.

### Validation Summary

- Required closure commands executed successfully (`uv sync`, Python/version/import checks, `isort`, `black`, `flake8`, notebook JSON parse, markdownlint, git cleanliness checks).
- `pytest` also passes (`15 passed`) and notebook-relative dataset path resolves from `notebooks/`.
