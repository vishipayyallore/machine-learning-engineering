# WI-045 — EDA Migration

**Phase:** 5 (18-Jun-2026 to 24-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 32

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

Migrate all EDA content from `notebooks/01_data_understanding.ipynb` into Section 3
of `notebooks/final_consolidated.ipynb`. Every chart must retain its three-part
interpretation cell.

---

## TASKS

### 1. Migrate EDA charts into Section 3 (P0)

Source notebook: `notebooks/01_data_understanding.ipynb`

Required charts to migrate (minimum):
- Target distribution bar chart (`churn_distribution.png`)
- At least 6 categorical bivariate comparisons vs Churn
- Numerical distributions (tenure, MonthlyCharges, TotalCharges histograms)
- Correlation heatmap

Each chart cell must be followed immediately by its three-part interpretation cell:
1. **Observation:** what the chart shows (specific numbers).
2. **Business interpretation:** what this means for customer churn.
3. **ML implication:** how this should influence model features or expectations.

### 2. Verify all figure save paths are correct (P0)

All `plt.savefig()` calls must target `../reports/figures/` relative to the notebook
location. Verify paths are consistent with `FIGURES_PATH` constant defined in the first
cell.

### 3. Run EDA section in isolation to verify (P0)

Run only cells in Section 3. All charts must display and all files must save without
error.

---

## WHAT NOT TO DO

- ❌ Do not copy charts without their three-part interpretation cells.
- ❌ Do not alter EDA conclusions — migrate faithfully, then polish in WI-052.

---

## DEFINITION OF DONE

- [ ] All required EDA charts present in Section 3
- [ ] Every chart followed by three-part interpretation cell
- [ ] All figures save to `../reports/figures/` without error
- [ ] Section 3 runs clean in isolation
- [ ] Notebook committed
