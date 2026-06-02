# Work Items Tracker

> Update Status as work progresses: 🔴 Pending · 🟡 WIP · 🟢 Done

For submission-specific WI sets, see `docs/requirements/02-trimester-2-apex-project.md` under `WI Mapping By Submission`.

**Gate health and tightened risks:** `docs/requirements/06-gate-health-and-risks.md` (summary updated when a milestone closes).

---

## Phase 1 — Repository Setup (22-May-2026 to 25-May-2026)

| WI | Title | Priority | Status | Target | Notes |
| --- | --- | --- | --- | --- | --- |
| [WI-001](WI-001-repository-initialization.md) | Repository Initialization | P0 | 🟢 Done | 22-May | Strict closure verified |
| [WI-002](WI-002-python-uv-setup.md) | Environment Setup | P0 | 🟢 Done | 22-May | Strict closure verified |
| [WI-003](WI-003-dependencies.md) | Package Validation | P0 | 🟢 Done | 22-May | Strict closure verified |
| [WI-004](WI-004-folder-structure.md) | Folder Structure Validation | P0 | 🟢 Done | 23-May | Strict closure verified |
| [WI-005](WI-005-notebook-scaffolding.md) | Notebook Scaffolding | P1 | 🟢 Done | 23-May | Operationally closed; scaffold-only constraint superseded by later notebook implementation |
| [WI-006](WI-006-dataset-placement.md) | Dataset Placement | P1 | 🟢 Done | 24-May | Raw IBM Telco dataset retained at `data/01-raw/Telco_customer_churn.xlsx` with 7,043 rows × 21 columns; references completed; loader validated via `src/modeling/pipeline.py::load_raw_dataset` |
| [WI-007](WI-007-readme-baseline.md) | README Baseline | P1 | 🟢 Done | 25-May | Strict closure verified; Swamy-only framing and PowerShell-first setup wording completed |
| [WI-008](WI-008-report-outline.md) | Report Outline | P1 | 🟢 Done | 25-May | Strict closure verified |
| [WI-009](WI-009-initial-validation-pass.md) | Initial Validation Pass | P1 | 🟢 Done | 25-May | Strict closure verified |

---

## Phase 2 — EDA (26-May-2026 to 03-Jun-2026)

| WI | Title | Priority | Status | Target | Notes |
| --- | --- | --- | --- | --- | --- |
| [WI-010](WI-010-data-loading-inspection.md) | Data Loading & Inspection | P0 | 🟢 Done | 26-May | Strict closure verified; shape/head/info/describe(object)/columns/dtypes all present with markdown interpretation; feature roles documented; TotalCharges dtype anomaly flagged; bugs fixed; notebook runs clean end-to-end |
| [WI-011](WI-011-data-dictionary.md) | Data Dictionary | P0 | 🟢 Done | 26-May | 21 features documented; exported as `reports/data-dictionary.xlsx` |
| [WI-012](WI-012-target-distribution.md) | Target Distribution | P0 | 🟢 Done | 27-May | Class imbalance bar chart + three-part interpretation in `notebooks/01_data_understanding.ipynb` §3; figure exported to `reports/figures/churn_target_distribution.png`; merged in PR #19 |
| [WI-013](WI-013-missing-values.md) | Missing Values | P1 | 🟢 Done | 27-May | Missingness profiled, blank-string handling for TotalCharges documented and executed in notebook |
| [WI-014](WI-014-duplicates.md) | Duplicates Check | P1 | 🟢 Done | 28-May | Full-row and customer-level duplicate checks documented with keep decision rationale |
| [WI-015](WI-015-datatype-corrections.md) | Datatype Corrections | P1 | 🟢 Done | 28-May | TotalCharges coercion and numeric dtype verification completed and documented |
| [WI-016](WI-016-target-encoding.md) | Target Encoding | P1 | 🟢 Done | 29-May | Explicit Churn mapping (Yes→1, No→0) completed with post-checks |
| [WI-017](WI-017-interim-processed-output.md) | Save Interim Dataset | P1 | 🟢 Done | 29-May | `data/02-interim/telco_cleaned.csv` saved and load-back verified in notebook |
| [WI-018](WI-018-univariate-eda.md) | Univariate EDA | P0 | 🟢 Done | 30-May | Histograms + KDE for tenure/MonthlyCharges/TotalCharges + SeniorCitizen count plot; three-part interpretation per chart; figures exported to `reports/figures/`; merged in PR #24 |
| [WI-019](WI-019-categorical-eda.md) | Categorical EDA | P0 | 🟢 Done | 31-May | 5 features analyzed (Contract, InternetService, PaymentMethod, PhoneService, TechSupport); distribution + churn-rate charts per feature; three-part interpretation per chart; figures exported to `reports/figures/`; merged in PR #26 |
| [WI-020](WI-020-bivariate-eda.md) | Bivariate EDA | P0 | 🟢 Done | 01-Jun | ≥ 6 comparisons (tenure, Contract, MonthlyCharges, InternetService, TotalCharges + additional categoricals vs Churn); per-chart three-part interpretation; stacked crosstab charts; individual figures saved to `reports/figures/`; merged in PR #28 |
| [WI-021](WI-021-correlation-analysis.md) | Correlation Analysis | P1 | 🟢 Done | 01-Jun | Numeric features Pearson heatmap; top 3 positive/negative correlations with Churn documented; `tenure`↔`TotalCharges` multicollinearity caveat (≈ 0.83); three-part interpretation; `correlation_heatmap.png` exported; merged in PR #30 |
| [WI-022](WI-022-interpretation-quality-gate.md) | Interpretation Quality Gate | P0 | 🟢 Done | 02-Jun | All charts audited; 25 visualisations across 15 figures confirmed (exceeds min 10); all three-part interpretations tightened; SeniorCitizen % updated; Summary table updated with WI-022 compliance note; merged in PR #32 |
| [WI-023](WI-023-outline-submission-package.md) | Week 2 Outline Submission | P0 | 🟢 Done | 03-Jun | Stage gate passed: preliminary LR demo in `02_data_preprocessing.ipynb`; `final_consolidated.ipynb` at Week-2 maturity; `final-report-outline.md` updated; `final-report-outline.pdf` exported; checkpoint commit pushed; merged in PR #34 |

---

## Strict Closure Verification — Phase 1 + WI-010/WI-011 (25-May-2026)

- [x] WI-001 — `pyproject.toml`, `.gitignore`, initial commit present; repo name matches convention
- [x] WI-002 — `uv sync` runs clean; virtual environment resolves all declared dependencies
- [x] WI-003 — All packages in `pyproject.toml` import without error in the active environment
- [x] WI-004 — All folders (`data/01-raw/`, `data/02-interim/`, `data/03-processed/`, `models/`, `notebooks/`, `src/data_preprocessing/`, `src/feature_engineering/`, `src/modeling/`, `src/evaluation/`, `reports/figures/`, `docs/`) exist and match `docs/01-repository-structure.md`
- [x] WI-005 — Notebooks `01_` through `05_` and `final_consolidated.ipynb` are present and named correctly
- [x] WI-006 — `data/01-raw/Telco_customer_churn.xlsx` exists (7,043 rows × 21 columns); `src/modeling/pipeline.py::load_raw_dataset` is present and callable
- [x] WI-007 — `README.md` contains Swamy-only scope statement and PowerShell-first setup instructions
- [x] WI-008 — `reports/final-report-outline.md` exists and reflects current project phases
- [x] WI-009 — CI passes (Python lint, notebook JSON parse, markdownlint)
- [x] WI-010 — `notebooks/01_data_understanding.ipynb` contains shape/head/info/describe/columns/dtypes outputs with markdown interpretation; TotalCharges dtype anomaly documented; notebook runs clean end-to-end
- [x] WI-011 — `reports/data-dictionary.xlsx` exists with exactly 21 features documented

### Verification Notes

- Git history is unshallowed; repository root commit is present (`025faa636b96005749aa56fa096657dc955151a2`).
- CI-aligned checks pass locally: `uv sync`, `isort`, `black`, `flake8` (critical + complexity pass), recursive notebook JSON parse, `pytest` (`15 passed`), and markdownlint (`0 errors` on README/docs).
- `reports/data-dictionary.xlsx` contains 21 rows with 21 unique feature names in `Column`.
- Raw dataset file remains in place with expected shape `(7043, 21)`.

---

## Phase 3 — Feature Engineering & Baseline Model (04-Jun-2026 to 10-Jun-2026)

| WI | Title | Priority | Status | Target | Notes |
| --- | --- | --- | --- | --- | --- |
| [WI-024](WI-024-tenure-grouping.md) | TenureGroup Feature | P0 | 🟢 Done | 04-Jun | Section 3 in `notebooks/03_feature_engineering.ipynb`: `TenureGroup` via WI bins + src cross-check; `tenure_group_distribution.png` and `tenure_group_churn_rate.png` in `reports/figures/`; business rationale and three-part interpretations; encoding in Section 5 |
| [WI-025](WI-025-service-count-feature.md) | TotalServices Feature | P1 | 🟡 WIP | 04-Jun | `add_total_services_count()` in `src/feature_engineering/features.py` and applied in notebook 03 cell 7 (column `total_services`); churn-rate-by-services chart and rationale markdown pending |
| [WI-026](WI-026-revenue-per-tenure-feature.md) | AvgMonthlyRevenue Feature | P1 | 🟡 WIP | 05-Jun | `revenue_per_tenure` created in notebook 03 cell 7 with `np.where(tenure>0, TotalCharges/tenure, 0.0)` safe division; boxplot vs Churn and fallback rationale markdown pending |
| [WI-027](WI-027-contract-risk-flag.md) | ContractRisk Feature | P1 | 🟡 WIP | 05-Jun | `contract_risk_flag = (Contract == 'Month-to-month').astype(int)` in notebook 03 cell 7; churn-rate differential print/markdown and business rationale pending |
| [WI-029](WI-029-categorical-encoding.md) | Categorical Encoding | P0 | 🟡 WIP | 05-Jun | `pd.get_dummies(..., drop_first=True, dtype=int)` applied to 16 categorical columns in notebook 03 cell 7; `customerID` dropped in `clean_raw_for_features()`; encoding-decisions markdown and data-leakage caveat pending |
| [WI-029A](WI-029A-outlier-handling-decision.md) | Outlier Handling Decision | P1 | 🔴 Pending | 06-Jun | IQR check + box plots + per-column decision markdown not yet present in notebook 03 |
| [WI-029B](WI-029B-feature-selection-decision.md) | Feature Selection Decision | P1 | 🔴 Pending | 07-Jun | Post-encoding feature count + high-correlation check + selection-decision markdown not yet present in notebook 03 |
| [WI-028](WI-028-save-processed-dataset.md) | Save Processed Dataset | P0 | 🟢 Done | 07-Jun | `data/03-processed/telco_features.csv` written in notebook 03 cell 8 with `df_model_ready.to_csv()` and reload-shape assertion; file present on disk |
| [WI-030](WI-030-train-test-split.md) | Train-Test Split | P0 | 🟢 Done | 07-Jun | Stratified 80/20 with `random_state=42` and `stratify=y` implemented in `notebooks/04_model_building.ipynb` cell 8 and re-used in `notebooks/05_model_evaluation.ipynb` cell 7; self-contained load from `data/03-processed/telco_features.csv` in cell 7 |
| [WI-031](WI-031-scaling-discipline.md) | Scaling Discipline | P0 | 🟡 WIP | 08-Jun | `StandardScaler` placed inside `sklearn.Pipeline` in notebook 04 cell 8 and notebook 05 cell 8, so scaler is fitted only on training data; `models/scaler.pkl` extracted and saved in notebook 05 cell 11; standalone data-leakage-prevention markdown cell still pending |
| [WI-032](WI-032-baseline-model.md) | Baseline Model | P0 | 🟡 WIP | 08-Jun | LR baseline (`max_iter=1000`, `class_weight='balanced'`, `random_state=42`) trained in notebook 04 cell 8; `models/baseline_model.joblib`, `baseline_metrics.json`, and `baseline_summary.md` saved by `save_baseline_artifacts()`; EXP-01 row in experiment tracker table still pending |
| [WI-033](WI-033-metrics.md) | Metrics | P0 | 🟡 WIP | 09-Jun | All 5 metrics computed via `evaluate_binary_classifier()` and printed in priority order (recall → f1 → roc-auc → precision → accuracy) in notebook 04 cell 9; threshold-compliance table vs Section 35 targets pending |
| [WI-034](WI-034-confusion-matrix-interpretation.md) | Confusion Matrix | P0 | 🟡 WIP | 09-Jun | `ConfusionMatrixDisplay` plot saved to `reports/figures/confusion-matrix-best-model.png` in notebook 05 cell 11; FN print-line present; four-quadrant business-meaning markdown table and explicit FN-cost callout pending |
| [WI-035](WI-035-baseline-business-interpretation.md) | Baseline Business Interpretation | P1 | 🔴 Pending | 10-Jun | Dedicated markdown section covering top 3–4 churn drivers, model limitations, and 2–3 retention recommendations not yet added to notebook 05 |
| [WI-035A](WI-035A-progress-submission-package.md) | Week 5 Progress Submission | P0 | 🔴 Pending | 10-Jun | Stage gate: EXP-01 logging in `final_consolidated.ipynb`, Phase 3 progress notes in `reports/final-report-outline.md`, PDF export, and checkpoint commit/push all still pending |

---

## Phase 4 — Model Comparison & Tuning (11-Jun-2026 to 17-Jun-2026)

| WI | Title | Priority | Status | Target | Notes |
| --- | --- | --- | --- | --- | --- |
| [WI-036](WI-036-decision-tree-benchmark.md) | Decision Tree Benchmark | P0 | 🟢 Done | 11-Jun | `DecisionTreeClassifier(max_depth=5, class_weight='balanced', random_state=42)` trained and scored in notebook 05 cell 8–9; metrics flow into the recall-sorted comparison table |
| [WI-037](WI-037-random-forest-benchmark.md) | Random Forest Benchmark | P0 | 🟡 WIP | 11-Jun | `RandomForestClassifier` benchmark trained in notebook 05 cell 8 (`random_state=42`); params diverge from WI spec (uses `n_estimators=200, max_depth=8, min_samples_split=10` instead of bare `n_estimators=100`) — either align to spec or document the deviation as an academic choice |
| [WI-038](WI-038-lr-tuning.md) | LR Tuning | P1 | 🟡 WIP | 12-Jun | `GridSearchCV` with `scoring='recall'` and pipeline `(StandardScaler → LogisticRegression)` in notebook 05 cell 8; grid is reduced (`C ∈ {0.1, 1.0, 10.0}`, no penalty sweep, `cv=3`) compared to the WI spec (`C ∈ {0.01, 0.1, 1, 10}`, `penalty ∈ {l1, l2}`, `cv=5`) — either expand to spec or document scope reduction |
| [WI-039](WI-039-rf-tuning.md) | RF Tuning | P1 | 🟡 WIP | 12-Jun | `GridSearchCV` with `scoring='recall'`, `cv=3` over RF in notebook 05 cell 8; grid (`n_estimators ∈ {100, 200}`, `max_depth ∈ {6, 10}`, `min_samples_split ∈ {5, 10}`) close to but not identical to spec (`max_depth ∈ {5, 10, None}`, `min_samples_split ∈ {2, 5}`, `cv=5`) — align grid or document the deviation |
| [WI-040](WI-040-roc-analysis.md) | ROC Analysis | P0 | 🟡 WIP | 13-Jun | All five fitted estimators plotted with `RocCurveDisplay.from_estimator()` on shared axes in notebook 05 cell 11; random-chance diagonal included; figure saved to `reports/figures/roc-curve-comparison.png`; explicit markdown identifying the highest-AUC model and noting Recall-vs-AUC trade-offs pending |
| [WI-041](WI-041-model-comparison-table.md) | Model Comparison Table | P0 | 🟡 WIP | 14-Jun | `comparison` DataFrame built and sorted by `recall → f1 → roc_auc` in notebook 05 cell 9; saved to `models/model_comparison.csv`; `Meets_Thresholds` column (Recall ≥ 0.70 AND F1 ≥ 0.70 AND ROC-AUC ≥ 0.75) and the trade-off markdown cell still pending |
| [WI-042](WI-042-overfitting-check.md) | Overfitting Check | P0 | 🔴 Pending | 15-Jun | Train-vs-test recall table with `Gap` and `Overfit Flag` columns not yet built in notebook 05 |
| [WI-043](WI-043-best-model-decision.md) | Best Model Decision | P0 | 🟡 WIP | 16-Jun | Best model auto-selected as top row of recall-sorted comparison and saved to `models/best_model.pkl` + `models/scaler.pkl` in notebook 05 cell 11; explicit gated rationale (threshold gate → overfit gate → recall pick) and technical/business/trade-offs markdown still pending |
| [WI-043A](WI-043A-experiment-tracking.md) | Experiment Tracking Table | P1 | 🔴 Pending | 17-Jun | Consolidated EXP-01 → EXP-05 markdown table with actual metric values and `✅ SELECTED` annotation not yet added to notebook 05 (and not yet mirrored into `final_consolidated.ipynb`) |

---

## Phase 5 — Consolidation (18-Jun-2026 to 24-Jun-2026)

| WI | Title | Priority | Status | Target | Notes |
| --- | --- | --- | --- | --- | --- |
| [WI-044](WI-044-consolidated-notebook.md) | Consolidated Notebook | P0 | 🔴 Pending | 18-Jun | final_consolidated.ipynb skeleton |
| [WI-045](WI-045-eda-migration.md) | EDA Migration | P0 | 🔴 Pending | 19-Jun | Source: 01_data_understanding.ipynb |
| [WI-046](WI-046-modeling-migration.md) | Modeling Migration | P0 | 🔴 Pending | 20-Jun | No cross-notebook dependencies |
| [WI-047](WI-047-business-insights-finalization.md) | Business Insights Finalization | P1 | 🔴 Pending | 21-Jun | Quantified recommendations |
| [WI-048](WI-048-final-report-draft.md) | Final Report Draft | P1 | 🔴 Pending | 22-Jun | Uses WI-008 institutional 12 sections |
| [WI-048A](WI-048A-notebook-structure-check.md) | Notebook Structure Check | P0 | 🔴 Pending | 22-Jun | 12 notebook headers, Kernel → Run All |
| [WI-049](WI-049-repository-cleanup.md) | Repository Cleanup | P1 | 🔴 Pending | 23-Jun | data/01-raw/ unchanged, .gitignore verified |
| [WI-050](WI-050-full-notebook-validation.md) | Full Notebook Validation | P0 | 🔴 Pending | 24-Jun | All 5 notebooks + consolidated clean, CI pass |

---

## Phase 6 — Polish & Submission (25-Jun-2026 to 30-Jun-2026)

| WI | Title | Priority | Status | Target | Notes |
| --- | --- | --- | --- | --- | --- |
| [WI-051](WI-051-visualization-polish.md) | Visualization Polish | P1 | 🔴 Pending | 25-Jun | Titles, axes, dpi=150 |
| [WI-052](WI-052-narrative-polish.md) | Narrative Polish | P1 | 🔴 Pending | 26-Jun | what/why/interpretation/impact |
| [WI-053](WI-053-readme-finalization.md) | README Finalization | P1 | 🔴 Pending | 27-Jun | Actual results, personal framing |
| [WI-054](WI-054-references-finalization.md) | References Finalization | P1 | 🔴 Pending | 27-Jun | Dataset, libraries, institutional guide |
| [WI-055](WI-055-final-package-assembly.md) | Final Package Assembly | P0 | 🔴 Pending | 28-Jun | All deliverables verified, CI pass |
| [WI-056](WI-056-final-submission-validation.md) | Final Submission Validation | P0 | 🔴 Pending | 30-Jun (internal); institutional window 11-Jul to 21-Jul | Section 36 checklist, PDF verified, PR to main |

---

## Summary

| Phase | WIs | P0 | P1 | Done | WIP | Pending |
| --- | --- | --- | --- | --- | --- | --- |
| Phase 1 | 9 | 4 | 5 | 9 | 0 | 0 |
| Phase 2 | 14 | 8 | 6 | 14 | 0 | 0 |
| Phase 3 | 15 | 9 | 6 | 3 | 8 | 4 |
| Phase 4 | 9 | 6 | 3 | 1 | 6 | 2 |
| Phase 5 | 8 | 5 | 3 | 0 | 0 | 8 |
| Phase 6 | 6 | 2 | 4 | 0 | 0 | 6 |
| **Total** | **61** | **34** | **27** | **27** | **14** | **20** |

> Reconciliation note (25-May-2026): Phase 3 and Phase 4 WIs were re-classified against repo evidence. `🟡 WIP` indicates the core code/artifact is on disk and CI-clean but at least one WI sub-requirement (typically the markdown narrative, threshold table, or experiment-tracker row) is still missing. Use the per-row Notes column for the exact gap.
