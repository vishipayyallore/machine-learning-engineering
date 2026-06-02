# WI-035 — Baseline Business Interpretation

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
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

Write a baseline business interpretation section in `notebooks/05_model_evaluation.ipynb`
summarizing the key churn drivers found so far, the model's limitations, and initial
retention recommendations. This is where enterprise reasoning becomes an academic advantage.

---

## TASKS

### 1. Summarize key churn drivers (P0)

Based on EDA and baseline model results, identify the top 3–4 churn drivers:
- Month-to-month contract: highest single predictor
- Low tenure: new customers leave early
- High monthly charges: dissatisfaction or cost sensitivity
- Fewer services subscribed: weaker engagement

Support each finding with a specific observation from WI-018 through WI-020.

### 2. Document model limitations (P0)

- Class imbalance: the model may be biased toward the majority class (non-churners).
- Logistic Regression assumes linear decision boundary.
- Feature correlations (tenure vs TotalCharges) may reduce coefficient interpretability.

### 3. Write initial retention recommendations (P1)

Based on findings, provide 2–3 actionable business recommendations:
- Offer incentives to convert month-to-month customers to annual contracts.
- Focus retention campaigns on customers in the 0–12 month tenure group.
- Monitor high-monthly-charge customers with low service subscriptions.

---

## WHAT NOT TO DO

- ❌ Do not write generic statements — back every claim with a specific observation.
- ❌ Do not recommend deployment or dashboards — out of scope.

---

## WHAT TO DO

- ✅ Write specific, evidence-backed churn driver summaries.
- ✅ Document model limitations honestly.
- ✅ Provide 2–3 concrete retention recommendations.
- ✅ Commit with `feat: baseline business interpretation`.

---

## DEFINITION OF DONE

- [ ] Top 3–4 churn drivers identified with evidence
- [ ] Model limitations documented
- [ ] 2–3 retention recommendations written
- [ ] All claims backed by specific EDA observations
- [ ] Notebook committed
