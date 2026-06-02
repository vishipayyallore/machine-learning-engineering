# WI-052 — Narrative Polish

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

Polish all markdown narrative cells in `notebooks/final_consolidated.ipynb`. Every
section's lead cell must follow the what/why/interpretation/impact structure. Remove all
placeholder text. Verify three-part chart interpretations throughout.

---

## TASKS

### 1. Audit each section's lead markdown cell (P0)

Each section must answer all four questions:

- **What:** What was done in this section? (one sentence)
- **Why:** Why was this step necessary for the ML pipeline? (one sentence)
- **Interpretation:** What did the results show? (specific, quantified)
- **Impact:** What does this mean for the model or business? (one sentence)

### 2. Remove all placeholder and TODO text (P0)

Search all markdown cells for these patterns and replace with actual content:
- `TBD`, `TODO`, `[placeholder]`, `[insert]`, `[value]`, `[actual]`

### 3. Verify three-part chart interpretations in EDA (P0)

Each chart in Section 3 must be followed by a markdown cell with exactly these three
labeled components:

```markdown
**Observation:** [what the chart shows — cite specific numbers]

**Business interpretation:** [what this means for customer churn]

**ML implication:** [how this influences feature importance or model expectations]
```

### 4. Section 12 conclusions must reference metric outcomes (P0)

The Conclusions section must state whether the project met the Section 35 thresholds
and summarize the top 3 findings.

---

## WHAT NOT TO DO

- ❌ Do not write generic ML textbook descriptions.
- ❌ Do not leave any TBD or placeholder text.
- ❌ Do not alter code cells — markdown only.

---

## DEFINITION OF DONE

- [ ] All 12 sections follow what/why/interpretation/impact structure
- [ ] Zero TBD or placeholder text remaining
- [ ] All EDA charts have three-part interpretation cells
- [ ] Section 12 references actual metric outcomes
- [ ] Notebook committed
