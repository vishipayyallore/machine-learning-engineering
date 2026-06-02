# WI-004 — Folder Structure

**Phase:** 1 (22-May-2026 to 25-May-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 6, `docs/01-repository-structure.md`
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

Verify the repository folder structure matches `docs/01-repository-structure.md` exactly.
Resolve the data directory naming discrepancy and confirm all required directories and
`__init__.py` files exist.

---

## CURRENT STATUS

- **`data/01-raw/`:** ✅ (contains dataset)
- **`data/02-interim/`:** ✅ (exists, empty)
- **`data/03-processed/`:** ✅ (exists, empty)
- **`notebooks/`:** ✅ (5 workflow notebooks)
- **`reports/figures/`:** ✅
- **`models/`:** ✅ (canonical location for `best_model.pkl`, `scaler.pkl`)
- **`src/data_preprocessing/`:** ✅
- **`src/feature_engineering/`:** ✅
- **`src/modeling/`:** ✅
- **`src/evaluation/`:** ✅
- **Naming resolution:** `data/02-interim/` (cleaned intermediates) and `data/03-processed/`
  (model-ready datasets) confirmed as canonical per `docs/01-repository-structure.md`. ✅ Resolved.

---

## TASKS

### 1. Read `docs/01-repository-structure.md` first (P0)

This is the single source of truth for directory layout. Compare it against the actual
structure. Do not rename directories based on this work item — only based on that document.

### 2. Resolve data directory naming discrepancy (P0)

If `docs/01-repository-structure.md` confirms `02-interim` and `03-processed`, the current
layout is correct — document this as resolved. If it specifies different names, update
accordingly. Do NOT rename `data/01-raw/` under any circumstances.

### 3. Add `.gitkeep` to empty tracked directories (P1)

Ensure empty directories that must be tracked have `.gitkeep` files:
- `data/02-interim/`
- `data/03-processed/`
- `reports/figures/`

### 4. Verify `src/__init__.py` chain (P1)

Confirm every `src/` sub-module has an `__init__.py`:
- `src/__init__.py`
- `src/data_preprocessing/__init__.py`
- `src/feature_engineering/__init__.py`
- `src/modeling/__init__.py`
- `src/evaluation/__init__.py`

---

## CONSTRAINTS

- 🚨 Do not rename or move `data/01-raw/` or its contents.
- 🚨 `docs/01-repository-structure.md` is the canonical spec — it overrides this WI.

---

## WHAT NOT TO DO

- ❌ Do not create directories not in the canonical structure.
- ❌ Do not move dataset files.
- ❌ Do not rename directories without reading `docs/01-repository-structure.md` first.

---

## WHAT TO DO

- ✅ Read `docs/01-repository-structure.md` before making any changes.
- ✅ Add `.gitkeep` to empty tracked directories.
- ✅ Confirm all `src/` `__init__.py` files exist.
- ✅ Document the naming resolution decision in a commit message.

---

## DEFINITION OF DONE

- [x] Structure confirmed against `docs/01-repository-structure.md`
- [x] Data directory naming discrepancy resolved and documented
- [x] Empty tracked directories have `.gitkeep`
- [x] All `src/` `__init__.py` files present
- [x] `data/01-raw/` contents untouched

---

## STRICT CLOSURE VERIFICATION (22-May-2026)

- [x] Confirm structure matches `docs/01-repository-structure.md`.
- [x] Confirm `data/01-raw/`, `data/02-interim/`, `data/03-processed/`, `models/`, `notebooks/`, `reports/figures/`, `src/`, and `tests/` exist.
- [x] Confirm `.gitkeep` exists in `data/02-interim/`, `data/03-processed/`, and `reports/figures/`.
- [x] Confirm all `src` package `__init__.py` files exist.
- [x] Confirm `data/01-raw/` has no diff.
- [x] Add `**Status:** Done` to the WI file only after all checks pass.

### Validation Summary

- Current repository structure matches the numbered Phase-1 canonical layout in `docs/01-repository-structure.md`.
- Required data, model, report, notebook, src, and tests directories are present.
- Required `.gitkeep` and `src/**/__init__.py` files are present.
