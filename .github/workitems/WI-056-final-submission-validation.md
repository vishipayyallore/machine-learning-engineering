# WI-056 — Final Submission Validation

**Phase:** 6 (25-Jun-2026 to 30-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 36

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

Final validation before submission. Run the Section 36 checklist from `03-execution-plan.md`
in full. Do not mark this work item done until every checklist item is checked and
documented. This is the last gate before the PR to `main`.

---

## TASKS

### 1. Run Section 36 validation checklist (P0)

Read Section 36 of `03-execution-plan.md` and check every item. Document each as ✅ or ❌
with a brief note. If any item is ❌, fix it before proceeding.

### 2. Final Kernel Restart → Run All on consolidated notebook (P0)

`notebooks/final_consolidated.ipynb` must run clean end-to-end.
Final cell must print: `Notebook execution complete.`
Zero errors permitted.

### 3. Verify metric thresholds met (P0)

From Section 35 of `03-execution-plan.md`:

| Metric | Target | Achieved | Status |
| --- | --- | --- | --- |
| Accuracy | 75–85% | [fill in] | ✅ / ❌ |
| Recall | ≥ 70% | [fill in] | ✅ / ❌ |
| F1 | ≥ 70% | [fill in] | ✅ / ❌ |
| ROC-AUC | ≥ 0.75 | [fill in] | ✅ / ❌ |

If any metric is ❌: do not submit without documenting the gap with a written justification
in the Conclusions section. A documented gap is better than an undocumented one.

### 4. Confirm `data/01-raw/` is unchanged (P0)

```bash
git diff HEAD -- data/01-raw/
```

Must return empty output. Any modification to `data/01-raw/` is a critical violation.

### 5. Export Final Project Report to PDF and verify (P0)

The institutional deliverable is a **Final Project Report PDF**, not a notebook export.
Export `reports/final-report.md` to PDF using pandoc:

```bash
pandoc reports/final-report.md -o reports/final-report.pdf
```

If pandoc is not installed:

```bash
winget install --id JohnMacFarlane.Pandoc
```

Verify the exported PDF:
- Opens without errors
- All 12 institutional sections are present and readable
- Experiment tracker table renders correctly
- Figure references display (or note any that did not render)
- No truncated content or layout breaks

Document the export method and any rendering issues in the PR description.

Note: The consolidated notebook (`final_consolidated.ipynb`) is a separate deliverable
submitted as `.ipynb` — it does not need to be exported to PDF.

### 6. Update work-items-tracker.md to 🟢 Done (P1)

Mark WI-056 as 🟢 Done in `.github/workitems/work-items-tracker.md`.
Confirm all Phase 6 items are marked.

---

## WHAT NOT TO DO

- ❌ Do not mark Done if any threshold is unmet without documented justification.
- ❌ Do not skip the Section 36 checklist — it is the institutional gate.
- ❌ Do not push to `main` without this WI passing.

---

## DEFINITION OF DONE

- [ ] Section 36 checklist completed and documented
- [ ] `final_consolidated.ipynb` runs clean end-to-end
- [ ] All metric thresholds met (or gap documented with justification)
- [ ] `data/01-raw/` confirmed unchanged
- [ ] `reports/final-report.pdf` exported and verified (opens, all 12 sections readable)
- [ ] work-items-tracker.md updated
- [ ] PR to `main` created
