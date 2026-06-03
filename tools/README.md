# `tools/` — Reusable PowerShell and Python Scripts

Maintenance and reproducibility utilities for the **Customer Churn Prediction ML** repo. These scripts are **not** part of the ML pipeline; they support audits, smoke tests, and one-off regeneration tasks that would otherwise clutter the repo root.

> Modelling code (imported by notebooks and `tests/`) belongs in `src/`. Keep `tools/` for standalone scripts you run directly.

## Layout

| Subfolder | Language | Naming convention | Purpose |
|-----------|----------|--------------------|---------|
| `psscripts/` | PowerShell | `Verb-Noun.ps1` (PascalCase, approved PowerShell verb) | Environment, smoke tests, housekeeping. |
| `pyscripts/` | Python    | `snake_case.py` (PEP 8) | Notebook execution, figure regeneration, audits. |

Naming rules are codified in `.cursor/rules/07_file-naming-conventions.mdc`.

## Current scripts

### `pyscripts/`

- **`docx_to_md.py`** — Extracts text and simple tables from a `.docx` file into Markdown. Useful for converting requirement documents into colocated `.md` staging artifacts.

  ```powershell
  .\.venv\Scripts\python.exe tools/pyscripts/docx_to_md.py --input docs/requirements/Project_Guidace.docx --output-same-folder
  ```

- **`nb_run.py`** — Executes a Jupyter notebook end-to-end **in memory** via `nbclient` (bypassing nbconvert's pre-flight validator) so its side-effect figures land in `reports/figures/` without touching the notebook on disk. Used to validate WI-018 / WI-019 EDA outputs.

  ```powershell
  $Env:MPLBACKEND = "Agg"
  .\.venv\Scripts\python.exe tools/pyscripts/nb_run.py
  ```

- **`nb_dump.py`** — Lists the code cells in `notebooks/01_data_understanding.ipynb` that contain `savefig` / `fig_path` references; handy when auditing which figures the notebook produces.

  ```powershell
  .\.venv\Scripts\python.exe tools/pyscripts/nb_dump.py
  ```

- **`verify_workitem_evidence.py`** — Sweeps the disk state cited by Phase 1 and Phase 2 WI strict-closure sections (scaffolding files, folder structure, notebook scaffolds, raw dataset SHA-256 + shape, reports, interim dataset shape / dtype / null count, data dictionary row count, EDA figures). Exits `0` when every check passes, `1` otherwise — suitable for ad-hoc agent gating before declaring a WI done.

  ```powershell
  .\.venv\Scripts\python.exe tools/pyscripts/verify_workitem_evidence.py
  .\.venv\Scripts\python.exe tools/pyscripts/verify_workitem_evidence.py --phase 1
  .\.venv\Scripts\python.exe tools/pyscripts/verify_workitem_evidence.py --phase 2 --no-shape
  ```

- **`verify_workitem_catalog.py`** — Audits Work-Item ID consistency across the three sources of truth: `docs/requirements/04-work-items.md` (canonical spec), `.github/workitems/WI-*.md` (disk files), and `.github/workitems/work-items-tracker.md` (tracker). Exits `0` when all three sets agree, `1` otherwise. Pure stdlib (no extra dependencies).

  ```powershell
  .\.venv\Scripts\python.exe tools/pyscripts/verify_workitem_catalog.py
  ```

- **`pdf_to_md.py`** — Extracts text from PDF files into Markdown. Designed for batch conversion of planning
  and requirement documents; used by `Convert-RequirementsToMarkdown.ps1`.

  ```powershell
  uv run python tools/pyscripts/pdf_to_md.py --input docs/requirements --output-same-folder
  ```

- **`pdf_to_markdown.py`** — Simpler single-file PDF extractor using `pymupdf` (primary) or `pypdf`
  (fallback). Lighter-weight alternative to `pdf_to_md.py` when only basic text extraction is needed.

  ```powershell
  uv run python tools/pyscripts/pdf_to_markdown.py path/to/file.pdf
  ```

- **`pptx_to_md.py`** — Extracts slide text, tables, and optionally slide notes from `.pptx` files into
  Markdown staging artifacts. Used by `Convert-RequirementsToMarkdown.ps1` for PPTX inputs.

  ```powershell
  uv run python tools/pyscripts/pptx_to_md.py --input "path/to/deck.pptx" --include-notes
  ```

- **`md_to_pdf_reportlab.py`** — Converts a Markdown report to PDF using ReportLab Platypus.
  Supports headings (`#`–`###`), paragraphs, bullets, tables, and inline formatting. Requires
  `reportlab` (install separately: `pip install reportlab`).

  ```powershell
  uv run python tools/pyscripts/md_to_pdf_reportlab.py --input reports/final-report-outline.md
  ```

### `psscripts/`

- **`Convert-RequirementsToMarkdown.ps1`** — Batch-converts `.pdf`, `.docx`, and `.pptx` files in a target folder into Markdown beside the source files, reusing the Python converters in `tools/pyscripts/`.

  ```powershell
  .\tools\psscripts\Convert-RequirementsToMarkdown.ps1
  .\tools\psscripts\Convert-RequirementsToMarkdown.ps1 -Path docs/requirements
  ```

- `.gitkeep` preserves the folder when no additional PowerShell helpers exist.

## Governance pointers

- Repository layout: `docs/01-repository-structure.md` (single source of truth).
- Naming conventions: `.cursor/rules/07_file-naming-conventions.mdc`.
- Project entry point: root `CLAUDE.md`.
- Always-applied agent guardrails: `.github/copilot-instructions.md` and `.cursor/rules/`.
