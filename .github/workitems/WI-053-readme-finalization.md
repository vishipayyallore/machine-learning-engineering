# WI-053 — README Finalization

**Phase:** 6 (25-Jun-2026 to 30-Jun-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 35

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

Finalize `README.md` with actual results from the completed project. Replace all
placeholder metrics. Confirm personal project framing and all 7 required sections.
Validate with markdownlint.

---

## TASKS

### 1. Update results section with actual values (P0)

Replace any placeholder or TBD content with actual values:
- Best model name and Experiment ID (e.g., "RF Tuned — EXP-05")
- Final Recall, F1, ROC-AUC values (4 decimal places)
- Top 3 churn drivers with supporting evidence

### 2. Verify personal project framing (non-negotiable) (P0)

Per `CLAUDE.md` and `.cursor/rules/swamy_personal_learning_only.mdc`:

- README must frame this as **Swamy PKV's personal M.Sc. DSAI (Trimester 2) project**.
- Do not use general-audience language.
- Do not imply this repository is maintained for other learners, employers, or the public.

### 3. Verify all 7 required sections are present (P0)

The following sections must be present (per WI-007):
1. Introduction / Project Overview
2. Dataset
3. Project Structure
4. Installation (`uv sync`)
5. Notebooks (ordered list with descriptions)
6. Results (metrics and key findings)
7. References

### 4. Validate with markdownlint (P0)

```bash
npx --yes markdownlint-cli2 "README.md"
```

Zero errors required before committing.

---

## WHAT NOT TO DO

- ❌ Do not reword README to imply a general or public audience.
- ❌ Do not remove the personal project framing.

---

## DEFINITION OF DONE

- [ ] TBD placeholders replaced with actual results
- [ ] Personal project framing confirmed
- [ ] All 7 required sections present
- [ ] markdownlint passes with zero errors
- [ ] README committed
