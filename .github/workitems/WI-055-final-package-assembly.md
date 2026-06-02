# WI-055 — Final Package Assembly

**Phase:** 6 (25-Jun-2026 to 30-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Sections 35, 36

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

Assemble the final submission package: verify all required deliverables exist, run a
full CI pass, and create the release commit. This is the penultimate step before WI-056
final validation.

---

## TASKS

### 1. Verify all required deliverables exist (P0)

| Deliverable | Path | Required |
| --- | --- | --- |
| Consolidated notebook | `notebooks/final_consolidated.ipynb` | ✅ |
| Final report | `reports/final-report.md` | ✅ |
| Figures | `reports/figures/` (≥ 8 files) | ✅ |
| Best model | `models/best_model.pkl` | ✅ |
| Scaler | `models/scaler.pkl` | ✅ |
| README | `README.md` | ✅ |
| References | `docs/references.md` | ✅ |
| Work items tracker | `.github/workitems/work-items-tracker.md` | ✅ |

### 2. Run full CI suite (P0)

```bash
uv sync
uv run isort --check-only --diff src/
uv run black --check --line-length 127 --target-version py312 src/
uv run flake8 src/ --count --select=E9,F63,F7,F82 --show-source --statistics
uv run flake8 src/ --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
uv run python -c "import json,glob; [json.load(open(p,encoding='utf-8')) for p in glob.glob('notebooks/**/*.ipynb', recursive=True)]"
npx --yes markdownlint-cli2 "README.md" "docs/**/*.md"
```

All checks must pass.

### 3. Create release commit (P0)

Commit message: `feat: final submission package — Phase 6 complete`

The branch is now ready for PR to `main`.

---

## DEFINITION OF DONE

- [ ] All required deliverables verified present
- [ ] Full CI suite passes with zero errors
- [ ] Release commit created with correct message
- [ ] Branch ready for PR to `main`
