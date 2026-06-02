# `.claude/` — optional Claude Code extras

This folder is for **Claude Code** (or similar) **runtime** add-ons you
choose to keep **beside** the repository's main agent layout.

## Canonical layout (do not duplicate here)

- Always-on assistant rules:
  `.github/copilot-instructions.md`, `.cursor/rules/`
- Repeatable procedures:
  `.github/skills/` ↔ `.cursor/skills/` (`SKILL.md` files)
- Delegated audits and fresh-context tasks:
  `.cursor/agents/` ↔ `.github/agents/`
- Reusable prompt skeletons:
  `.github/prompts/` (for example `task-prompt.md`,
  `smart-prompt-framework-guide.md`)
- Entry and map:
  Root **`CLAUDE.md`**

Keeping long policy **only** in copilot instructions and Cursor rules avoids
**drift** between `CLAUDE.md`, `.claude/`, and Cursor.

## What you *may* put under `.claude/`

Short, **task-local** files (for example one-off prompt fragments or
Claude Code-specific hooks) that are **not** mirrored elsewhere, **if**
you use Claude Code CLI conventions.

Any `.claude/` helper content that guides learning outputs should preserve
this repository's style:

- Swamy-only personal learning tone
- Original synthesis (no copy-paste source text)
- Plain-English explanations before technical detail
- First-person reflection where appropriate
- Realistic business grounding when useful
- Mermaid diagrams with ASCII fallback for process explanations

This repo does **not** require a `.claude/agents/` tree; custom subagents
already live under **`.cursor/agents/`** (mirrored to **`.github/agents/`**).
If Claude-native agent paths are needed, copy from there rather than
maintaining divergent definitions.

## Keep context aligned

This repository is a personal machine-learning-engineering workspace, not
a deployed enterprise platform. Keep helper content aligned to this
repository.

Where visual explanation improves clarity, prefer Mermaid diagrams plus an
ASCII fallback so the idea remains readable in plain-text contexts.
