# WI-050 — Full Notebook Validation

**Phase:** 5 (18-Jun-2026 to 24-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Sections 31, 36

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

Run all notebooks clean (Kernel Restart → Run All for each) and verify zero errors. Run
CI checks. This is the final execution validation before Phase 6 polishing begins.

---

## TASKS

### 1. Execute all numbered notebooks in sequence (P0)

Kernel Restart → Run All for each notebook:

1. `notebooks/01_data_understanding.ipynb`
2. `notebooks/02_data_preprocessing.ipynb`
3. `notebooks/03_feature_engineering.ipynb`
4. `notebooks/04_model_building.ipynb`
5. `notebooks/05_model_evaluation.ipynb`
6. `notebooks/final_consolidated.ipynb`

For each: record pass/fail. If fail, note the notebook, cell number, and error type.
Fix all errors before proceeding to Phase 6.

### 2. Run CI checks (P0)

```bash
uv run isort --check-only --diff src/
uv run black --check --line-length 127 --target-version py312 src/
uv run flake8 src/ --count --select=E9,F63,F7,F82 --show-source --statistics
uv run flake8 src/ --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
uv run python -c "import json,glob; [json.load(open(p,encoding='utf-8')) for p in glob.glob('notebooks/**/*.ipynb', recursive=True)]"
npx --yes markdownlint-cli2 "README.md" "docs/**/*.md"
```

All checks must pass before Phase 6 begins.

### 3. Document validation results (P0)

Add a markdown cell at the top of `final_consolidated.ipynb` summarising:

```markdown
## Validation Status
- Last full execution: [date]
- Notebooks validated: 6/6
- CI checks: ✅ Pass
```

---

## DEFINITION OF DONE

- [ ] All 6 notebooks run clean (Kernel Restart → Run All)
- [ ] Zero execution errors across all notebooks
- [ ] All CI checks pass
- [ ] Validation status cell added to consolidated notebook
- [ ] Committed
