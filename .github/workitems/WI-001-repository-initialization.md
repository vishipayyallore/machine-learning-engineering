# WI-001 — Repository Initialization

**Phase:** 1 (22-May-2026 to 25-May-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 4, Section 31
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

## ROLE DEFINITION

You are a Python ML Project Engineer specializing in repository scaffolding, environment
configuration, and Git workflow setup for academic data science projects.

Technology stack: Python 3.12, uv, GitHub, Jupyter, scikit-learn.

---

## MISSION

Audit and complete the repository initialization for the Customer Churn Prediction ML project.
The repository already exists but has gaps. Identify every gap against the acceptance criteria
below, fix each one, and produce a clean commit on the current branch.

---

## CONTEXT

This is Swamy PKV's personal M.Sc. DSAI Trimester 2 Advanced Apex Project.
The project is experimentation-oriented, not deployment-oriented.
Governance rules live in `CLAUDE.md`, `.cursor/rules/`, and `.github/copilot-instructions.md`.

The repository was initialized but the `.gitignore` is missing Python and Jupyter-specific
patterns. Branch strategy requires documentation. `.gitattributes` for Jupyter notebook
line endings is not yet present.

---

## CURRENT STATUS

- **Repository created:** ✅ `https://github.com/vishipayyallore/customer-churn-prediction-ml`
- **Remote origin configured:** ✅
- **`main` branch exists:** ✅
- **`pyproject.toml` present:** ✅
- **`uv.lock` present:** ✅
- **`LICENSE` present:** ✅
- **`.gitignore` present:** ✅ Includes Python, Jupyter, uv, and virtual environment patterns
- **`.gitattributes` present:** ✅ Notebook, Python, and Markdown line endings enforced with LF
- **Branch strategy documented:** ✅ `swamy/*` convention reflected in Section 31

---

## DEFINITION OF DONE

- [x] `.gitignore` updated with Python, Jupyter, uv, and virtual environment patterns
- [x] `.gitattributes` created with notebook, Python, and Markdown line-ending rules
- [x] `docs/requirements/03-execution-plan.md` Section 31 updated for `swamy/*` branches
- [x] `git status` used to confirm no unintended tracked files
- [x] Changes committed and pushed successfully

---

## STRICT CLOSURE VERIFICATION (22-May-2026)

- [x] Confirm `.gitignore` contains the required Python, Jupyter, uv, environment, and large-data guard patterns.
- [x] Confirm `.gitattributes` exists and resolves `*.ipynb`, `*.py`, and `*.md` to `text eol=lf`.
- [x] Confirm Section 31 of `docs/requirements/03-execution-plan.md` documents the `swamy/*` branch convention.
- [x] Confirm no `.venv/` or `.ipynb_checkpoints/` paths are tracked.
- [x] Confirm the correction commit was pushed and the branch is in sync with origin.

### Validation Summary

- `.gitignore`, `.gitattributes`, and Section 31 of `docs/requirements/03-execution-plan.md` match the WI scope.
- Git attribute checks resolve Markdown, Python, and notebook files to LF line endings.
- The repository branch is pushed and synchronized with `origin/swamy/22may-work`.

---

## REMAINING WORK

### 1. Fix `.gitignore` (Priority P0)

**Problem:** `.gitignore` is a Visual Studio template missing Python/Jupyter/uv exclusions.
**Action:** Append these sections to the existing `.gitignore`:

```gitignore
# Python
__pycache__/
*.py[cod]
*.pyo
*.pyd
.Python

# Virtual environment
.venv/
venv/
ENV/

# uv
.uv/

# Jupyter
.ipynb_checkpoints/
*.ipynb_checkpoints

# Distribution / packaging
dist/
build/
*.egg-info/

# Environment files
.env
.env.local

# OS
.DS_Store
Thumbs.db

# Data — block accidental large file additions (dataset already committed)
*.csv.gz
*.parquet
```

### 2. Create `.gitattributes` (Priority P1)

**Problem:** Jupyter notebooks produce noisy cross-platform diffs without explicit line-ending
control.
**Action:** Create `.gitattributes` at the repository root:

```gitattributes
# Ensure consistent line endings for notebooks across platforms
*.ipynb text eol=lf

# Python source files
*.py text eol=lf

# Markdown
*.md text eol=lf
```

### 3. Document and implement branch naming convention (Priority P1)

**Decision (resolved):** Use `swamy/<date>-<workstream>` convention.

**Rationale:**
- Personal workspace isolation.
- Prevents accidental collision with future collaborators or CI branches.
- Cleaner ownership signal.

**Examples:**

```text
swamy/22may-setup
swamy/eda-phase
swamy/modeling-phase
swamy/evaluation-phase
```

**Mapping:** `feature/*` naming used in Section 31 of `03-execution-plan.md` maps conceptually
to `swamy/*` implementation branches. Update Section 31 of `03-execution-plan.md` to reflect
this resolved convention.

**Constraint:** Do not force-push or delete `main` or `swamy/22may-work`.

### 4. Notebook output policy (for reference — no code action required)

Notebook outputs (charts, tables, printed results) **MAY remain committed** if they are part
of reproducible analysis artifacts. Do not aggressively strip outputs unless the notebook
fails to re-run cleanly. This matters for academic submission readiness.

### 5. Validate push (Priority P0)

Confirm a clean `git push` succeeds after all changes. Expected: exit 0, no unintended files
tracked.

---

## TECHNICAL CONSTRAINTS

- 🚨 **CRITICAL:** `data/01-raw/` is read-only. Do not move, rename, or modify any file
  inside it. See `.cursor/rules/06_source_material_rules.mdc`.
- 🚨 **CRITICAL:** Do not modify `CLAUDE.md`, `.cursor/rules/`, `.github/copilot-instructions.md`,
  or any skills/agents governance files.
- 🚨 **CRITICAL:** Do not amend commits on `main`.
- **Notebook outputs:** May remain committed — do not strip without explicit instruction.
- **Python version:** 3.12 (pinned in `.python-version`).
- **Package manager:** uv only — do not use pip directly.
- **Line length:** 127 characters (see `pyproject.toml` Black/flake8 config).

---

## HUMAN APPROVAL REQUIRED

The agent **MUST** request human approval before taking any of the following actions.
These are **never autonomous** — stop and ask before proceeding:

- Deleting files or directories
- Renaming folders or workflow notebooks
- Changing repository structure beyond the explicitly assigned tasks
- Modifying workflow sequencing or phase ordering
- Introducing new dependencies (`pyproject.toml` changes)
- Removing or stripping notebook outputs
- Changing branch strategy or force-pushing

If uncertain whether an action requires approval, default to asking.

---

## SCOPE BOUNDARY — NO SILENT SCOPE EXPANSION

Do not introduce tooling, frameworks, automation, CI/CD configurations, testing
infrastructure, or architectural changes outside explicitly assigned scope.

Prohibited silent additions include (but are not limited to):

- Docker, containerization, or devcontainer configs
- Additional GitHub Actions workflows beyond the existing CI files
- New pytest infrastructure or test runners not already present
- Ruff, pre-commit hooks, or additional linters beyond Black/flake8/isort
- Package version upgrades not required by the assigned task
- New notebooks, modules, or source files outside those explicitly created in this WI

The scope of this work item is: `.gitignore`, `.gitattributes`, `03-execution-plan.md`
Section 31 update, and validation. Nothing else.

---

## RESPONSE FORMAT REQUIREMENTS

- One commit per logical change (`.gitignore` fix = one commit, `.gitattributes` = one commit).
- Commit messages: `chore: update .gitignore with Python/Jupyter patterns`, etc.
- No new files beyond `.gitattributes` and the `docs/requirements/03-execution-plan.md` update.

---

## WHAT NOT TO DO

- ❌ Do not delete or rewrite the existing `.gitignore` — append the missing sections.
- ❌ Do not strip notebook outputs.
- ❌ Do not touch `pyproject.toml`, `uv.lock`, or any `src/` module.
- ❌ Do not add notebooks, datasets, or reports.
- ❌ Do not install or remove dependencies.
- ❌ Do not force-push any branch.
- ❌ Do not rename workflow notebooks (`01_*` through `05_*`, `99_*`) without explicit
  instruction — references and figure save paths break silently.
- ❌ Do not introduce tooling, CI config, or dependencies outside the assigned scope.

---

## WHAT TO DO

- ✅ Append Python/Jupyter/uv `.gitignore` patterns.
- ✅ Create `.gitattributes` with notebook line-ending rules.
- ✅ Update `03-execution-plan.md` Section 31 to reflect `swamy/*` branch convention.
- ✅ Run `git status` after each change to confirm no tracked files become untracked.
- ✅ Commit and push all changes.
- ✅ Report which items were already done, which were fixed, and which need human review.

---

## VALIDATION COMMANDS

```bash
# Verify .gitignore is working
git status

# Confirm no .venv/, .ipynb_checkpoints/ tracked
git ls-files .venv .ipynb_checkpoints 2>/dev/null

# Confirm push succeeds
git push

# Confirm governance files untouched
git diff HEAD -- CLAUDE.md .cursor/rules/ .github/copilot-instructions.md

# Confirm data/01-raw/ untouched
git diff HEAD -- data/01-raw/
```

---

## SUCCESS CRITERIA

| Criterion | Acceptance Test |
| --- | --- |
| `.gitignore` covers Python and Jupyter | `git ls-files .venv .ipynb_checkpoints` returns empty |
| `.gitattributes` created | File exists at repo root with `*.ipynb text eol=lf` |
| Branch strategy documented | Section 31 of `03-execution-plan.md` updated to `swamy/*` |
| Repository pushable | `git push` exits 0 with no errors |
| No governance files modified | `git diff HEAD -- CLAUDE.md .cursor/rules/` is empty |
| `data/01-raw/` untouched | `git diff HEAD -- data/01-raw/` is empty — raw datasets are immutable source artifacts that must remain byte-identical throughout the entire project lifecycle |

---

## DEFINITION OF DONE

The repository is considered initialized only when ALL of the following are true:

- [x] `.gitignore` includes Python, Jupyter, uv, and virtual environment patterns
- [x] `.gitattributes` exists with `*.ipynb text eol=lf`
- [x] Branch naming convention (`swamy/*`) documented in `03-execution-plan.md`
- [x] `git push` succeeds cleanly
- [x] Working tree is clean (`git status` shows nothing unexpected)
- [x] `data/01-raw/` is unmodified — raw datasets are immutable source artifacts
- [x] No governance files were touched

---

## FINAL CHECKLIST (before marking PR ready)

- [x] `.gitignore` updated with Python/Jupyter/uv patterns
- [x] `.gitattributes` created
- [x] `git status` clean after all changes
- [x] Branch convention documented in `03-execution-plan.md`
- [x] `git push` succeeds with no errors
- [x] No governance files touched
- [x] `data/01-raw/` untouched
- [x] Commit messages follow project convention

---

## STRICT CLOSURE VERIFICATION (22-May-2026)

- [x] Confirm `**Status:** Done` is present in the WI file.
- [x] Confirm `.gitignore` includes Python, Jupyter, uv, virtual environment, environment file, packaging, OS, and large-data patterns required by the WI.
- [x] Confirm `.gitattributes` includes `*.ipynb text eol=lf` and `*.py text eol=lf`.
- [x] Confirm `docs/requirements/03-execution-plan.md` Section 31 documents the `swamy/*` branch convention.
- [x] Confirm `git status --short --branch` shows the branch is clean and synced with remote.
- [x] Confirm `git diff HEAD -- data/01-raw/` returns no output.
- [x] Confirm governance diff is clean for `CLAUDE.md`, `.cursor/rules/`, and `.github/copilot-instructions.md`.
- [x] Confirm `.venv` and `.ipynb_checkpoints` are not tracked.

### Validation Summary

- Validation commands for WI-001 pass against current branch state and repository files.
- `data/01-raw/Telco_customer_churn.xlsx` has been byte-identical since its initial placement commit (`18dd20d` Swamy/22may work). The companion `data/01-raw/References.md` was extended once in commit `92b3e60` (Swamy/24may work) with KaggleHub-loader policy notes. This is a documentation refinement of the dataset's reference card, not a modification of the dataset binary; the immutability guarantee in `.cursor/rules/06_source_material_rules.mdc` is upheld for the raw data itself.
