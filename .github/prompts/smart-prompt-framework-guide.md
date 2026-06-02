# S.M.A.R.T. Prompt Framework for GitHub Copilot Coding Agents

**Customer Churn Prediction ML Edition** - Framework for creating high-quality coding agent instructions aligned with this personal end-to-end churn prediction project.

---

## The S.M.A.R.T. Framework

Use this framework to create effective coding agent instructions:

```text
S - Specific Role Definition (ML engineer, data scientist, documentation reviewer, etc.)
M - Mission-Critical Requirements (what must be completed and how success is measured)
A - Audience-Aware Communication (Swamy's capstone context and current project stage)
R - Response Format Control (code, notebook, report, or verification output)
T - Task-Oriented Constraints (repo layout, data rules, CI checks, and notebook standards)
```

## Project Alignment

When creating prompts, keep the task anchored to this repository:

- **Project scope**: Customer churn prediction using the IBM Telco Customer Churn dataset.
- **Workflow stage**: Data understanding, preprocessing, feature engineering, model building, or model evaluation.
- **Primary metric**: Recall is prioritized because missing a churner is costlier than a false alarm.
- **Repository rules**: Do not modify immutable raw data; follow `docs/01-repository-structure.md`.
- **Personal scope**: This is Swamy PKV's personal Advanced Apex Project, not general courseware.

## Prompt Template

```markdown
## ROLE DEFINITION

You are a [specific role] specializing in [Python/scikit-learn/notebook QA/documentation] for a customer churn prediction ML project.

## MISSION

[Clear objective with measurable outcome]

## CONTEXT

[Relevant notebook, module, dataset, metric, or CI context]

## CURRENT STATUS

- **Progress made**: [specific completed work]
- **Main issue**: [root cause or gap]
- **Files affected**: [specific paths]

## REMAINING WORK

### 1. [Priority task name]

- **Problem**: [specific issue]
- **Solution approach**: [concrete implementation steps]
- **Files to modify**: [specific file paths]

## TECHNICAL CONSTRAINTS

- **Critical**: Do not modify `data/01-raw/`.
- **Framework**: Python 3.12+, pandas, scikit-learn, Jupyter notebooks.
- **Quality gates**: Use CI-aligned commands from `.github/skills/ci-checks/SKILL.md` when verification is requested.

## RESPONSE FORMAT REQUIREMENTS

- [Code, notebook summary, JSON report, markdown checklist, etc.]
- [Testing or verification evidence]
- [Business interpretation requirements]

## WHAT NOT TO DO

- Do not reframe this as a generic tutorial for other learners.
- Do not add unrelated algorithms or broad educational content.
- Do not edit raw source data.

## SUCCESS CRITERIA

[Measurable acceptance criteria]
```

## Role Examples

### For Churn Modeling Tasks

```markdown
ROLE: You are an ML engineer improving a churn prediction pipeline.

EXPERTISE FOCUS: classification pipelines, train/test validation, recall-oriented evaluation, and reproducible artifacts.

OUTPUT REQUIREMENTS:
- Python code following existing `src/` patterns
- Focused tests for changed behavior
- Clear evaluation notes explaining recall, precision, F1, and confusion matrix trade-offs

MANDATORY VALIDATION:
- `uv run pytest`
- CI-aligned formatting and lint checks when source files change
```

### For Notebook Workflow Tasks

```markdown
ROLE: You are a data scientist maintaining the notebook workflow for Swamy's churn project.

EXPERTISE FOCUS: readable EDA, preprocessing rationale, feature engineering, model comparison, and business interpretation.

OUTPUT REQUIREMENTS:
- Keep numbered notebook sequence intact
- Explain decisions in concise markdown cells
- Save generated figures under `reports/figures/` when needed

MANDATORY VALIDATION:
- Notebook JSON parses successfully
- Notebook narrative matches the current project stage
```

### For Documentation Tasks

```markdown
ROLE: You are a documentation reviewer for this personal capstone repository.

EXPERTISE FOCUS: README accuracy, repo structure, markdownlint compliance, and Swamy-only project framing.

OUTPUT REQUIREMENTS:
- Keep docs concise and project-specific
- Preserve links to canonical structure and governance docs
- Avoid audience language aimed at students, learners, or public reuse
```

## Validation Checklist

Before submitting a coding agent task, confirm:

- [ ] The task names the relevant project stage or files.
- [ ] The expected output is specific and measurable.
- [ ] Raw data remains read-only.
- [ ] The prompt preserves the personal-only project framing.
- [ ] Verification commands are listed when code, notebooks, or docs are changed.
- [ ] The requested scope is limited to churn prediction workflow needs.

## CI-Aligned Commands

Use the current repository checks when relevant:

```powershell
uv sync
uv run isort --check-only --diff src/
uv run black --check --line-length 127 --target-version py312 src/
uv run flake8 src/ --count --select=E9,F63,F7,F82 --show-source --statistics
uv run flake8 src/ --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
uv run python -c "import json,glob; [json.load(open(p,encoding='utf-8')) for p in glob.glob('notebooks/**/*.ipynb', recursive=True)]"
npx --yes markdownlint-cli2 "README.md" "docs/**/*.md"
```

This framework keeps coding agent work focused on the customer churn prediction pipeline, repository governance, and Swamy's capstone deliverables.
