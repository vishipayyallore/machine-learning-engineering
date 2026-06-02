# Repository Structure

This document is the structure reference for Swamy PKV's personal
Customer Churn Prediction ML project.

## Core project layout

```text
machine-learning-engineering/
├── data/
│   ├── 01-raw/          # Immutable source datasets (read-only)
│   ├── 02-interim/      # Cleaned intermediate outputs
│   └── 03-processed/    # Model-ready datasets
├── notebooks/           # Numbered workflow notebooks (01_ to 05_, final)
├── src/
│   ├── data_preprocessing/
│   ├── feature_engineering/
│   ├── modeling/
│   └── evaluation/
├── models/              # Serialized artifacts (best_model.pkl, scaler.pkl)
├── reports/
│   └── figures/         # Exported report visuals
├── tests/               # Pytest suite for src modules
├── tools/
│   ├── psscripts/       # Reusable PowerShell utilities
│   └── pyscripts/       # Reusable Python utilities
└── docs/                # Project documentation
```

## Governance and assistant support folders

```text
machine-learning-engineering/
├── .github/             # Workflows, templates, prompts, canonical skills
├── .cursor/             # Rules, mirrored skills, Cursor agents
├── .copilot/            # Copilot settings
├── .claude/             # Optional Claude-specific local add-ons
└── CLAUDE.md            # Repository assistant entry point
```

## Notes

- Treat `data/01-raw/` as immutable source material.
- Keep `tools/` for maintenance/utilities only, not modelling pipeline code.
- Keep `.github/skills/` and `.cursor/skills/` mirrored in the same commit.
- Keep `.github/agents/` and `.cursor/agents/` mirrored in the same commit.
