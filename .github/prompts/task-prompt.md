# Customer Churn Prediction Repository Verification and Content Enhancement

## Context

You are working with **Customer Churn Prediction ML**, Swamy PKV's personal Advanced Apex Project for an end-to-end machine learning workflow using the IBM Telco Customer Churn dataset.

**Repository structure:**

- `data/01-raw/` - immutable source dataset and source references
- `data/02-interim/` - intermediate working data
- `data/03-processed/` - cleaned and transformed datasets
- `notebooks/` - numbered notebook workflow from EDA through evaluation
- `src/data_preprocessing/` - reusable preprocessing modules
- `src/feature_engineering/` - feature creation and transformation
- `src/modeling/` - training, pipelines, and artifacts
- `src/evaluation/` - metrics and model comparison helpers
- `reports/figures/` - exported charts and report outputs
- `models/` - serialized model artifacts (`best_model.pkl`, `scaler.pkl`)
- `docs/` - project documentation and governance

**Primary objective:**

Perform a comprehensive audit of the repository using customer churn project standards. Verify file contents, run structured checks when requested, and produce actionable reports with suggestions and fixes.

---

## Churn Project Verification Checks

### A. File Content Inspection

- Open and verify relevant files instead of relying on filenames alone.
- Ensure markdown formatting compliance.
- Check for completeness and consistency with the churn prediction objective.
- Verify there are no leftover references to unrelated repositories or templates.

### B. Workflow Alignment

- Confirm notebooks follow the expected sequence:
  - `01_data_understanding.ipynb`
  - `02_data_preprocessing.ipynb`
  - `03_feature_engineering.ipynb`
  - `04_model_building.ipynb`
  - `05_model_evaluation.ipynb`
- Verify `src/` modules support the notebook workflow without duplicating large notebook-only logic.
- Confirm model evaluation prioritizes recall while still reporting balanced metrics.

### C. Data Governance

- Treat `data/01-raw/` as read-only.
- Verify raw-data references and provenance remain accurate.
- Keep generated or transformed data outside the raw-data directory.
- Avoid committing large derived artifacts unless project rules explicitly allow them.

### D. Content Accuracy and Quality

- Verify technical correctness and alignment with supervised binary classification.
- Check examples and commands are current, relevant, and runnable.
- Verify Python type hints, docstrings, and public function behavior are accurate.
- Confirm business interpretation is tied to churn retention decisions.

### E. Naming Convention Compliance

- Use snake_case for Python files.
- Keep notebook names numbered and descriptive.
- Follow the canonical layout in `docs/01-repository-structure.md`.

### F. Broken Links and References

- Verify all internal cross-references work.
- Check README and docs navigation.
- Validate references to skills, subagents, workflows, and governance docs.
- Confirm no documentation implies this repository is general courseware.

### G. Code Organization

- Keep preprocessing, feature engineering, modeling, and evaluation logic in the matching `src/` packages.
- Avoid unrelated refactors while fixing narrow issues.
- Preserve existing public interfaces unless the task explicitly changes them.

### H. Notebook Quality

- Ensure notebook JSON parses successfully.
- Keep markdown cells concise and explanatory.
- Confirm plots, metrics, and conclusions match executed code.
- Avoid stale outputs that contradict current code.

---

## Output Requirements

### 1. SUMMARY

```json
{
  "repo_name": "customer-churn-prediction-ml",
  "total_files_checked": 0,
  "total_issues_found": 0,
  "project_compliance_percentage": 0.0,
  "high_severity_count": 0,
  "medium_severity_count": 0,
  "low_severity_count": 0,
  "suggested_next_steps": ["step1", "step2", "step3"]
}
```

### 2. DETAILED_REPORT

For each relevant file:

```json
{
  "file_path": "string",
  "category": "python|notebook|documentation|configuration|data-reference",
  "checks_passed": ["list of check keys, e.g., A,B,C,F,H"],
  "content_quality_score": "0-100",
  "issues": [
    {
      "id": "string (unique, e.g., CHURN-001)",
      "severity": "high|medium|low",
      "line_start": 0,
      "line_end": 0,
      "description": "string",
      "suggested_fix": "string",
      "fix_type": "replace|delete|add|rename|format|link-fix",
      "violation_type": "string (e.g., stale-reference, raw-data-edit, broken-link)"
    }
  ],
  "overall_status": "compliant|needs_updates|remove",
  "quick_fix_patch": "string or null"
}
```

### 3. WORKFLOW_COVERAGE_ANALYSIS

```json
{
  "notebook_coverage": {
    "data_understanding": "present|missing|needs_update",
    "data_preprocessing": "present|missing|needs_update",
    "feature_engineering": "present|missing|needs_update",
    "model_building": "present|missing|needs_update",
    "model_evaluation": "present|missing|needs_update"
  },
  "src_package_coverage": {
    "data_preprocessing": "present|missing|needs_update",
    "feature_engineering": "present|missing|needs_update",
    "modeling": "present|missing|needs_update",
    "evaluation": "present|missing|needs_update"
  },
  "gap_analysis": ["missing or stale workflow elements"]
}
```

### 4. QUALITY_ANALYSIS

```json
{
  "technical_accuracy_score": "0-100",
  "clarity_and_readability_score": "0-100",
  "code_quality_score": "0-100",
  "notebook_quality_score": "0-100",
  "documentation_quality_score": "0-100"
}
```

### 5. CROSS_REFERENCE_VALIDATION

```json
{
  "internal_links_valid": 0,
  "broken_internal_links": 0,
  "stale_project_references": 0,
  "external_link_validation": "needs_verification"
}
```

### 6. IMPROVEMENT_RECOMMENDATIONS

```json
{
  "structural_improvements": ["recommendation1"],
  "content_enhancements": ["recommendation2"],
  "code_improvements": ["recommendation3"],
  "notebook_improvements": ["recommendation4"],
  "documentation_improvements": ["recommendation5"]
}
```

---

## Formatting Rules

- Output JSON when the prompt explicitly requests a structured audit report.
- Use 2-space indentation for JSON.
- Escape patches in unified diff format.
- Use UTF-8 encoding.
- Quote all JSON keys and string values.

---

## Deliverables

1. Complete report following the customer churn project output requirements.
2. Compliance scoring and quality assessment.
3. Workflow coverage analysis with gap identification.
4. Cross-reference validation results.
5. Clear next steps to improve repository quality.

---

## Behavioral Expectations

- **Churn project focus**: Prioritize the supervised churn prediction workflow.
- **Data integrity**: Never edit raw source data.
- **Recall-aware evaluation**: Treat recall as the primary metric while reporting balanced context.
- **Repository fit**: Keep changes aligned with existing layout, skills, subagents, and docs.
- **Personal scope**: Preserve Swamy-only framing and avoid generic learner-facing language.

---

## Start Now

Open the relevant repository files, run requested checks, and produce the structured report following these requirements. Focus on churn prediction workflow quality, documentation accuracy, data governance, and CI-aligned verification.
