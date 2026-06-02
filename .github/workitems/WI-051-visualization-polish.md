# WI-051 — Visualization Polish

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

Polish all visualizations in `notebooks/final_consolidated.ipynb` to submission quality:
titles, axis labels, color scheme consistency, figure sizes, and saved figure resolution.
Re-run and re-save all figures after polishing.

---

## TASKS

### 1. Audit all figures against quality standards (P0)

Every figure must meet all of the following:

| Standard | Requirement |
| --- | --- |
| Title | Descriptive content title (not "Figure 1" or empty) |
| Axis labels | Both axes labeled; units included where applicable |
| Figure size | `figsize=(10, 6)` or wider |
| Save resolution | `dpi=150, bbox_inches='tight'` in every `savefig()` |
| Layout | `plt.tight_layout()` before `savefig()` |

### 2. Consistent color scheme (P1)

- Confusion matrix: `cmap='Blues'`
- Bar charts: seaborn default palette (`sns.color_palette()`)
- ROC curves: matplotlib default cycle (one color per model)
- No ad-hoc color assignments

### 3. Re-run all visualization cells and re-save figures (P0)

After polishing, run all cells that produce figures. Confirm `reports/figures/` is updated
with the polished outputs.

---

## WHAT NOT TO DO

- ❌ Do not introduce new charts — polish only, no additions.
- ❌ Do not change chart type or data — visual presentation only.

---

## DEFINITION OF DONE

- [ ] All figures have descriptive titles and labeled axes
- [ ] All `savefig()` calls use `dpi=150, bbox_inches='tight'`
- [ ] Consistent color scheme applied
- [ ] `reports/figures/` updated with polished outputs
- [ ] Notebook committed
