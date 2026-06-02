# WI-047 — Business Insights Finalization

**Phase:** 5 (18-Jun-2026 to 24-Jun-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Sections 23, 25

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

Finalize Section 11 (Business Interpretation) in `notebooks/final_consolidated.ipynb`.
Expand the WI-035 draft with actual metric values. Every claim must be backed by a
specific EDA observation or model output — no generic statements.

---

## TASKS

### 1. Finalize churn driver summary with actual numbers (P0)

Replace any placeholder text with specific values from the completed project:

- **Month-to-month contracts:** State the exact percentage of churners on this contract type
  vs retained customers (from EDA bivariate analysis).
- **Low tenure:** State the Recall of the model on the 0–12 month tenure segment if computed,
  or cite the EDA observation showing early-tenure churn concentration.
- **High monthly charges:** Reference the specific value range (e.g., median MonthlyCharges
  for churners vs retained) from the correlation/bivariate analysis.
- **Fewer services subscribed:** Reference the TotalServices distribution by churn label.

### 2. Finalize retention recommendations with quantified scope (P0)

Each recommendation must include a size estimate:

1. **Contract conversion incentives:** "X% of the customer base is on month-to-month
   contracts — converting Y% to annual would reduce the highest-risk cohort by Z customers."
2. **Early-tenure retention campaigns:** "N customers in the 0–12 month cohort represent
   the highest churn-rate segment — targeted at this group."
3. **High-charge / low-service monitoring:** "Customers with MonthlyCharges > [threshold]
   and TotalServices ≤ 2 represent the highest predicted churn probability."

### 3. Final check: no unsupported claims (P0)

Review every sentence in Section 11. Any claim not backed by a specific EDA chart,
metric value, or model output must be revised or removed.

---

## WHAT NOT TO DO

- ❌ Do not write generic ML or business platitudes.
- ❌ Do not recommend deployment, dashboards, or production systems — out of scope.
- ❌ Do not leave TBD or placeholder text.

---

## DEFINITION OF DONE

- [ ] Churn drivers updated with specific percentages and metric values
- [ ] Retention recommendations include quantified scope estimates
- [ ] Every sentence backed by specific evidence
- [ ] No TBD or placeholder text remains
- [ ] Notebook committed
