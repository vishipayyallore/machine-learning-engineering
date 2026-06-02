# WI-035A — Week 5 Progress Submission Package

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 26 (Week 5 Progress)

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

Package the Week 5 progress submission artifacts. This is a stage gate at the end of
Phase 3 — it confirms Phase 3 is complete (feature engineering, preprocessing, baseline
model), EXP-01 is logged, and the progress report draft exists before Phase 4 begins.

---

## STAGE GATE: WEEK 5 PROGRESS SUBMISSION

**Required deliverables:**
- Progress Report (PDF) — summary of work completed through Phase 3
- Single submission notebook: `notebooks/final_consolidated.ipynb` (updated through Phase 3)
- Experiment tracker with EXP-01 logged

**Required coverage:**
- Feature engineering decisions and rationale (WI-024 through WI-027)
- Baseline model trained and evaluated (WI-033)
- EXP-01 metrics recorded (Recall → F1 → ROC-AUC → Accuracy)
- `data/03-processed/` dataset saved and committed (WI-028)
- Preliminary tuning/evaluation plan for Phase 4: DT/RF benchmarks, LR/RF tuning,
  recall-first scoring, and expected experiment IDs (`EXP-02` through `EXP-05`)

---

## TASKS

### 1. Verify Phase 3 notebooks run cleanly (P0)

Run Kernel → Restart & Run All on `notebooks/final_consolidated.ipynb`.
Zero errors permitted.

### 2. Confirm EXP-01 is logged (P0)

Confirm the experiment tracker in `notebooks/final_consolidated.ipynb` contains EXP-01 with
actual metric values (no TBD). Required metrics in priority order:

| Experiment ID | Model | Scaling | Recall | F1 | ROC-AUC | Accuracy |
| --- | --- | --- | --- | --- | --- | --- |
| EXP-01 | LR Baseline | StandardScaler | [actual] | [actual] | [actual] | [actual] |

### 3. Confirm `data/03-processed/` output exists (P0)

```bash
ls data/03-processed/
```

Must include the processed dataset saved by WI-028 (e.g., `telco_features.csv`).

### 4. Draft progress report section in `reports/final-report-outline.md` (P1)

Update `reports/final-report-outline.md` to mark Phase 1, Phase 2, and Phase 3 sections
as complete. Add a brief progress note: what was done, what metric EXP-01 achieved, what
is next.

Add a short preliminary tuning/evaluation plan for Phase 4:
- Decision Tree benchmark (`EXP-02`)
- Random Forest benchmark (`EXP-03`)
- Logistic Regression tuning with recall-first scoring (`EXP-04`)
- Random Forest tuning with recall-first scoring (`EXP-05`)

Do not execute DT/RF/tuning in this WI; those are Phase 4 work items. This note satisfies
the progress-submission expectation for preliminary tuning/evaluation without moving
Phase 4 execution into the Phase 3 gate.

### 5. Export Progress Report to PDF and verify (P0)

The institutional deliverable is a **Progress Report PDF**, not a notebook export.
The progress report is `reports/final-report-outline.md` updated with Phase 3 completion
notes (step 4 above).

Export to PDF using pandoc:

```bash
pandoc reports/final-report-outline.md -o reports/progress-report-week5.pdf
```

If pandoc is not installed:

```bash
winget install --id JohnMacFarlane.Pandoc
```

Verify the exported PDF:
- Opens without errors
- Phase 1, Phase 2, Phase 3 sections are present and marked complete
- EXP-01 metrics are visible
- Formatting is clean — no garbled characters or layout breaks

Document the export method in the commit message.

### 6. Commit progress checkpoint (P1)

```bash
git add .
git commit -m "feat: week 5 progress submission checkpoint — EXP-01 complete"
git push
```

---

## CONSTRAINTS

- 🚨 Do not mark this WI done unless Phase 3 notebooks rerun cleanly end-to-end.
- 🚨 EXP-01 must have actual metric values — TBD is not acceptable.
- 🚨 Do not modify `data/01-raw/` — confirm with `git diff HEAD -- data/01-raw/` (must be empty).

---

## WHAT NOT TO DO

- ❌ Do not advance to Phase 4 before this gate passes.
- ❌ Do not submit with hidden state — always rerun from scratch first.
- ❌ Do not log EXP-01 as TBD.

---

## DEFINITION OF DONE

- [ ] `final_consolidated.ipynb` reruns cleanly through Phase 3 scope
- [ ] EXP-01 logged with actual metrics (no TBD)
- [ ] `data/03-processed/` output confirmed present
- [ ] `reports/final-report-outline.md` updated with Phase 3 progress notes
- [ ] Preliminary tuning/evaluation plan added for Phase 4 experiments
- [ ] `reports/progress-report-week5.pdf` exported and verified (opens, Phase 3 notes readable)
- [ ] `data/01-raw/` confirmed unchanged
- [ ] Progress checkpoint commit pushed
