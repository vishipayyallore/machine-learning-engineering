# WI-023 — Outline Submission Package

**Phase:** 2 (26-May-2026 to 03-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 26 (Week 2 Outline)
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

Package the Week 2 outline submission artifacts. This is a stage gate — it confirms that
the initial deliverables meet the institutional requirements for the outline checkpoint.

---

## CURRENT READINESS SNAPSHOT (24-May-2026)

Evidence-based checkpoint review is tracked in:

- `docs/requirements/05-week-2-readiness-checklist.md`

Current blocker summary:

- Final checkpoint commit and push are pending.

---

## STAGE GATE: WEEK 2 OUTLINE SUBMISSION

Per `docs/requirements/Project_Guidace.docx` Section 4:

**Required deliverables:**
- Project Outline Report (PDF)
- Single submission notebook (`.ipynb`): `notebooks/final_consolidated.ipynb` (Week-2 maturity)
- Data Dictionary

**Required coverage:**
- Problem statement
- Dataset details
- Proposed workflow
- Basic model experimentation plan
- Evaluation metrics plan
- Tuning strategy

---

## TASKS

### 1. Preliminary model experimentation (P0)

`Project_Guidace.docx` Section 4 and `03-execution-plan.md` Section 26 both require a
**baseline model** as part of the Week 2 outline deliverable — not just a plan.

Run a quick, untuned Logistic Regression on the cleaned numeric data from Phase 2 inside
`notebooks/02_data_preprocessing.ipynb`. This is a demonstration experiment only — it will
not use the full feature engineering pipeline from Phase 3.

```python
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Use cleaned numeric features only — no feature engineering at this stage
numeric_cols = df.select_dtypes(include='number').columns.drop('Churn').tolist()
X_demo = df[numeric_cols]
y_demo = df['Churn']

X_tr, X_te, y_tr, y_te = train_test_split(X_demo, y_demo, test_size=0.2, random_state=42, stratify=y_demo)
lr_demo = LogisticRegression(random_state=42, max_iter=1000)
lr_demo.fit(X_tr, y_tr)
print(classification_report(y_te, lr_demo.predict(X_te)))
```

Add a markdown cell:

> **Preliminary Experiment — Outline Demonstration Only:** This quick model run uses only
> numeric features without feature engineering or scaling. It is included to satisfy the
> Week 2 outline requirement for basic model experimentation. The full baseline model using
> engineered features, encoding, and StandardScaler is developed in Phase 3 (WI-030 to WI-033).

### 2. Verify notebook readiness (P0)

Confirm `notebooks/final_consolidated.ipynb` contains the Week-2 outline evidence:
- Problem statement markdown cell
- Dataset details and data dictionary reference
- Proposed workflow outline
- Initial dataset observations and any early EDA already completed

Source material can be developed from `01_data_understanding.ipynb` and
`02_data_preprocessing.ipynb`, but the submission artifact for this stage gate is a single
notebook file: `final_consolidated.ipynb`.

Run: Kernel → Restart & Run All → confirm no errors.

Full EDA coverage is not required for this Week-2 gate. `WI-018` through `WI-022` remain
Phase 2 execution work unless they are completed early.

### 3. Verify data dictionary (P0)

Confirm `reports/data-dictionary.xlsx` is complete (WI-011).

### 4. Update `reports/final-report-outline.md` (P1)

Mark Phase 1 and Phase 2 sections as in-progress or complete. Add week 2 submission notes.

### 5. Export Project Outline Report to PDF and verify (P0)

The institutional deliverable is a **Project Outline Report PDF**, not a notebook export.
Export `reports/final-report-outline.md` to PDF using pandoc:

```bash
pandoc reports/final-report-outline.md -o reports/final-report-outline.pdf
```

If pandoc is not installed:

```bash
# Install pandoc (Windows)
winget install --id JohnMacFarlane.Pandoc
# Then re-run the export command above
```

Verify the exported PDF:
- Opens without errors
- Problem statement, dataset details, and proposed workflow are readable
- Formatting is clean — no garbled characters or layout breaks

Document the export method in the commit message.

### 6. Commit and tag outline checkpoint (P1)

```bash
git add .
git commit -m "feat: week 2 outline submission checkpoint"
git push
```

---

## CONSTRAINTS

- 🚨 Do not mark this WI done unless the notebook reruns cleanly end-to-end.
- 🚨 Do not submit analysis that contains errors or broken cells.

---

## WHAT NOT TO DO

- ❌ Do not advance to Phase 3 before this gate passes.
- ❌ Do not submit with hidden state — always rerun from scratch first.

---

## WHAT TO DO

- ✅ Rerun notebooks end-to-end before packaging.
- ✅ Confirm data dictionary is present.
- ✅ Commit a clean checkpoint.

---

## DEFINITION OF DONE

- [x] Preliminary model experimentation run and documented in notebook
- [x] Notebooks rerun cleanly without errors
- [x] Data dictionary present and complete
- [x] `reports/final-report-outline.md` updated
- [x] Problem statement, dataset details, initial observations, and proposed workflow present in `final_consolidated.ipynb`
- [x] `reports/final-report-outline.pdf` exported and verified (opens, content readable)
- [x] Checkpoint commit pushed

---

## STRICT CLOSURE VERIFICATION (25-May-2026)

- [x] Confirm `notebooks/02_data_preprocessing.ipynb` contains preliminary Logistic Regression demo with outline-demonstration-only caveat markdown cell.
- [x] Confirm `notebooks/final_consolidated.ipynb` contains problem statement, dataset details, proposed workflow, and initial EDA observations; reruns cleanly.
- [x] Confirm `reports/data-dictionary.xlsx` present with 21 features (WI-011).
- [x] Confirm `reports/final-report-outline.md` updated with Phase 1 and Phase 2 progress notes.
- [x] Confirm `reports/final-report-outline.pdf` exported and present in repo.
- [x] Confirm checkpoint commit pushed with outline submission evidence.
- [x] Confirm `data/01-raw/` remains unmodified.
- [x] Confirm notebook JSON remains valid and loadable.

### Validation Summary

- PR #34 merged into `swamy/25may-work` on 25-May-2026 by Viswanatha Swamy.
- `notebooks/02_data_preprocessing.ipynb` updated with preliminary Logistic Regression experiment on cleaned numeric features (no Phase 3 engineering); outline-demonstration-only caveat documented.
- `notebooks/final_consolidated.ipynb` updated with Week-2 maturity content: problem statement, dataset details, proposed workflow, and initial EDA observations.
- `reports/final-report-outline.md` updated with Phase 1/2 completion status.
- `reports/final-report-outline.pdf` exported and present.
- Phase 2 stage gate passed; all 14 Phase 2 WIs complete.
- `data/01-raw/` untouched; notebook JSON validation passes.
