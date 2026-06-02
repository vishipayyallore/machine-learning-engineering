# WI-049 — Repository Cleanup

**Phase:** 5 (18-Jun-2026 to 24-Jun-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 31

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

Clean the repository: remove scratch and temporary files, verify `.gitignore` covers all
build artifacts, confirm `data/01-raw/` is untouched, and confirm `data/03-processed/` and
`reports/figures/` are complete.

---

## TASKS

### 1. Audit and remove scratch files (P0)

- Delete any scratch `*.py` files outside `src/` and `tests/`.
- Remove any `.csv` files accidentally placed outside `data/`.
- Remove `__pycache__` directories.
- Remove any `.ipynb_checkpoints` directories.

### 2. Verify `.gitignore` coverage (P0)

Confirm `.gitignore` includes at minimum:

```
*.pyc
__pycache__/
.ipynb_checkpoints/
.env
*.egg-info/
dist/
build/
.pytest_cache/
```

Do **not** add `*.ipynb` — notebook outputs are academic artifacts and must be committed.

### 3. Confirm `data/01-raw/` is unchanged (P0)

```bash
git diff HEAD -- data/01-raw/
```

Must return no output. If any diff exists, revert immediately — `data/01-raw/` is immutable
per `CLAUDE.md` and `.cursor/rules/06_source_material_rules.mdc`.

### 4. Confirm `reports/figures/` is complete (P0)

Required figures must exist:
- `churn_distribution.png`
- `confusion_matrix_baseline.png`
- `roc_curves_all_models.png`
- Minimum 6 bivariate EDA charts

### 5. Create optional report subdirectories (P1)

If not already present, create placeholder directories for report outputs:

```powershell
New-Item -ItemType Directory -Force -Path reports/tables, reports/final
New-Item -ItemType File -Force -Path reports/tables/.gitkeep, reports/final/.gitkeep
git add reports/tables/.gitkeep reports/final/.gitkeep
```

- `reports/tables/` — exported summary tables and metric comparison CSVs
- `reports/final/` — final PDF exports (`final-report.pdf`, `progress-report-week5.pdf`, etc.)

---

## WHAT NOT TO DO

- ❌ Do not add `*.ipynb` to `.gitignore`.
- ❌ Do not delete or modify anything in `data/01-raw/`.

---

## DEFINITION OF DONE

- [ ] Scratch files and `__pycache__` removed
- [ ] `.gitignore` validated against required patterns
- [ ] `data/01-raw/` confirmed unchanged (`git diff` is clean)
- [ ] `reports/figures/` complete
- [ ] `reports/tables/` and `reports/final/` created with `.gitkeep`
- [ ] Cleanup committed
