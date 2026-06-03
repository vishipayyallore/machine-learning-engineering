# Repository Structure

This document captures the preferred long-term structure for Swamy PKV's
personal ML learning repository, with clear separation between learning
artifacts and reusable code.

## Recommended learning-repo layout

```text
machine-learning-engineering/
├── src/
│   ├── common/
│   ├── preprocessing/
│   ├── feature_engineering/
│   ├── modeling/
│   ├── evaluation/
│   └── visualization/
├── modules/
│   ├── 01-python-for-ml/
│   ├── 02-math-foundations/
│   ├── 03-data-preprocessing/
│   ├── 04-regression/
│   ├── 05-classification/
│   ├── 06-decision-trees/
│   ├── 07-random-forests/
│   ├── 08-ensemble-learning/
│   ├── 09-clustering/
│   ├── 10-association-rules/
│   ├── 11-dimensionality-reduction/
│   ├── 12-model-selection/
│   ├── 13-feature-engineering/
│   ├── 14-nlp/
│   ├── 15-deep-learning/
│   ├── 16-mlops/
│   └── 17-deployment/
├── projects/
├── datasets/
├── notes/
├── docs/
└── tests/
```

## Current capstone implementation notes

- `src/` is reserved for reusable Python packages and modules.
- Learning-path notebooks, notes, exercises, and experiments belong under
  `modules/`, not `src/`.
- Project-specific data flows should remain explicit and traceable:
  raw -> interim -> processed.
- Treat immutable source data as read-only whenever the project defines a
  raw-data directory.

## Governance and assistant support folders

```text
machine-learning-engineering/
├── .github/
├── .cursor/
├── .copilot/
├── .claude/
└── CLAUDE.md
```

## Notes

- Keep `.github/skills/` and `.cursor/skills/` mirrored in the same commit.
- Keep `.github/agents/` and `.cursor/agents/` mirrored in the same commit.
- Keep repository wording Swamy-only and personal-learning focused.
