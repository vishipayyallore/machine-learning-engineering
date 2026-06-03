# Agent Instructions (Index)

This repository is Swamy PKV's personal machine-learning-engineering
learning workspace for M.Sc. DSAI (Trimester 2).

## Scope

Applies to code edits, documentation updates, notebooks, quizzes/discussions,
and automation inside this repository.

## Read First

1. `README.md` - repository purpose and current state
2. `CLAUDE.md` - entry point and policy map
3. `.github/copilot-instructions.md` - canonical assistant policy
4. `.cursor/rules/swamy_personal_learning_only.mdc` - Swamy-only scope
5. `.cursor/rules/05_primary-directives.mdc` - project constraints

## Precedence on Conflict

When files disagree, resolve in this order (highest priority first):

1. `.cursor/rules/swamy_personal_learning_only.mdc`
2. `.github/copilot-instructions.md`
3. `.cursor/rules/05_primary-directives.mdc`
4. `CLAUDE.md`
5. `README.md`

## Key Content Rules (Swamy Personal Learning Voice)

- Use original synthesis; do not copy-paste source material.
- Keep all outputs Swamy-only, not general-audience courseware.
- Write in first-person reflection where appropriate
  (for example, "I'm learning...", "I want to understand...").
- Explain ideas in plain English first, then add technical precision.
- Ground concepts with realistic business use cases when helpful.
- Explain equations in words; do not leave formulas unexplained.
- In notebooks, introduce concepts in Markdown before code cells.
- In code comments, explain algorithmic reasoning, not just syntax.
- Use descriptive variable names and fixed seeds for reproducibility.
- Keep quizzes/discussions original; do not copy author/course samples.
- Prefer Mermaid diagrams with ASCII fallback when process flow is clearer
  visually.

## Skills and Mirrors

Treat `.github/skills/` as canonical and keep `.cursor/skills/` mirrored in
the same commit. The same rule applies to `.cursor/agents/` and
`.github/agents/`.

## Optional Claude Add-ons

See `.claude/README.md` for how optional Claude-specific helpers fit this
repository.
