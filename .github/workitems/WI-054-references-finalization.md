# WI-054 — References Finalization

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

Finalize `docs/references.md` with all citations used in the project: dataset source,
libraries, institutional guide, and key references. Validate with markdownlint.

---

## TASKS

### 1. Dataset citation (P0)

Cite the IBM Telco Customer Churn dataset. Source details are in `data/01-raw/References.md`
(read-only — do not modify that file; copy the citation into `docs/references.md`).
Use APA format or the citation style specified by the institutional guide.

### 2. Core library citations (P0)

Include citations for each library used:
- scikit-learn (Pedregosa et al., 2011)
- pandas
- numpy
- matplotlib
- seaborn
- joblib

Use the citation format each library recommends (check their documentation).

### 3. Institutional guide reference (P1)

Reference the M.Sc. DSAI institutional project guide as the source of:
- The 12-section notebook structure requirement.
- The metric priority rule (Recall → F1 → ROC-AUC → Accuracy).
- The success threshold definitions (Section 35 of `03-execution-plan.md`).

### 4. Validate with markdownlint (P0)

```bash
npx --yes markdownlint-cli2 "docs/**/*.md"
```

Zero errors required.

---

## DEFINITION OF DONE

- [ ] Dataset citation added
- [ ] All core libraries cited
- [ ] Institutional guide referenced
- [ ] markdownlint passes with zero errors
- [ ] `docs/references.md` committed
