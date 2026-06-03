"""DOCX -> Markdown converter (raw extraction).

This script extracts text and simple tables from a DOCX into Markdown for
personal study. Treat the output as a staging artifact and synthesize it into
your own words before publishing elsewhere in the repo.

Usage (PowerShell):
  uv run python tools/pyscripts/docx_to_md.py --input docs/requirements/Project_Guidace.docx
  uv run python tools/pyscripts/docx_to_md.py --input docs/requirements --output-same-folder
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
from pathlib import Path

from docx import Document


def _is_within(child: Path, parent: Path) -> bool:
    try:
        child.resolve().relative_to(parent.resolve())
        return True
    except Exception:
        return False


def _clean_text(text: str) -> str:
    return " ".join(text.replace("\r", " ").replace("\n", " ").split()).strip()


def _split_paragraph_lines(text: str) -> list[str]:
    raw_lines = text.replace("\r", "\n").splitlines()
    return [_clean_text(line) for line in raw_lines if _clean_text(line)]


def _split_inline_bullets(text: str) -> tuple[str, list[str]]:
    parts = [_clean_text(part) for part in text.split("•") if _clean_text(part)]
    if not parts:
        return "", []
    return parts[0], parts[1:]


def _paragraph_to_markdown(paragraph) -> list[str]:
    raw_text = paragraph.text or ""
    paragraph_lines = _split_paragraph_lines(raw_text)
    if not paragraph_lines:
        return []

    text = paragraph_lines[0]

    style_name = getattr(getattr(paragraph, "style", None), "name", "") or ""
    if style_name.startswith("Heading"):
        level_text = "".join(ch for ch in style_name if ch.isdigit())
        level = int(level_text) if level_text else 1
        level = min(max(level, 1), 6)
        return [f"{'#' * level} {text}"]

    if style_name == "Title":
        return [f"# {text}"]

    if style_name.startswith("List Bullet"):
        return [f"- {text}"]

    if style_name.startswith("List Number"):
        return [f"1. {text}"]

    if re.match(r"^\d+\.\s+", text):
        return [f"## {text}"]

    if re.match(r"^[A-Z]\.\s+", text):
        heading_text, inline_bullets = _split_inline_bullets(text)
        bullet_lines = [f"- {line.lstrip('•').strip()}" for line in paragraph_lines[1:]]
        bullet_lines.extend(f"- {item}" for item in inline_bullets)
        return [f"### {heading_text}"] + bullet_lines

    output_lines: list[str] = []
    for index, line in enumerate(paragraph_lines):
        if line.startswith("•"):
            output_lines.append(f"- {line.lstrip('•').strip()}")
            continue

        base_text, inline_bullets = _split_inline_bullets(line)
        if inline_bullets:
            output_lines.append(base_text)
            output_lines.extend(f"- {item}" for item in inline_bullets)
            continue

        if index == 0 and re.match(r"^\d+\.\s+", line):
            output_lines.append(f"## {line}")
            continue

        output_lines.append(line)

    return output_lines


def _table_to_markdown(table) -> list[str]:
    rows = []
    for row in table.rows:
        values = [_clean_text(cell.text).replace("|", "\\|") for cell in row.cells]
        if any(values):
            rows.append(values)

    if not rows:
        return []

    column_count = max(len(row) for row in rows)
    normalized = [row + [""] * (column_count - len(row)) for row in rows]

    header = normalized[0]
    separator = ["---"] * column_count
    lines = [
        "| " + " | ".join(header) + " |",
        "| " + " | ".join(separator) + " |",
    ]

    for row in normalized[1:]:
        lines.append("| " + " | ".join(row) + " |")

    return lines


def docx_to_markdown(input_docx: Path, output_md: Path) -> None:
    document = Document(str(input_docx))
    output_md.parent.mkdir(parents=True, exist_ok=True)

    now = dt.datetime.now().astimezone()

    lines: list[str] = []
    lines.append(f"# Raw DOCX Extract: {input_docx.stem}")
    lines.append("")
    lines.append(f"- Source file: `{input_docx.name}`")
    lines.append(f"- Extracted at: {now:%Y-%m-%d %H:%M %Z}")
    lines.append("")
    lines.append(
        "> This is an automated extraction from a DOCX for personal study. "
        "Please **synthesize** into original notes before publishing elsewhere "
        "in the repository."
    )

    for paragraph in document.paragraphs:
        paragraph_lines = _paragraph_to_markdown(paragraph)
        if paragraph_lines:
            lines.append("")
            lines.extend(paragraph_lines)

    for index, table in enumerate(document.tables, start=1):
        table_md = _table_to_markdown(table)
        if table_md:
            lines.append("")
            lines.append(f"## Table {index}")
            lines.append("")
            lines.extend(table_md)

    output_md.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Convert DOCX file(s) to Markdown (raw extraction).")

    parser.add_argument(
        "--input",
        required=True,
        type=Path,
        help="Path to a .docx file or a directory containing DOCX files",
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory to write Markdown files (default: docs/exports)",
    )

    parser.add_argument(
        "--recursive",
        action="store_true",
        help="If input is a directory, search recursively for DOCX files.",
    )

    parser.add_argument(
        "--output-same-folder",
        action="store_true",
        help="Write each .md file in the same folder as its source .docx (overrides --output-dir).",
    )

    parser.add_argument(
        "--allow-source-material-output",
        action="store_true",
        help="Allow writing output under source-material/.",
    )

    return parser


def main() -> int:
    parser = build_arg_parser()
    args = parser.parse_args()

    workspace_root = Path(__file__).resolve().parents[2]
    source_material_dir = workspace_root / "source-material"

    output_dir = args.output_dir if args.output_dir is not None else workspace_root / "docs" / "exports"
    if _is_within(output_dir, source_material_dir) and not args.allow_source_material_output:
        raise SystemExit(
            "Refusing to write output under source-material/. Pass --allow-source-material-output if needed."
        )

    input_path: Path = args.input
    if not input_path.exists():
        raise SystemExit(f"Input path not found: {input_path}")

    docx_files: list[Path] = []
    if input_path.is_file():
        if input_path.suffix.lower() != ".docx":
            raise SystemExit("Input file must be a .docx")
        docx_files = [input_path]
    else:
        pattern = "**/*.docx" if args.recursive else "*.docx"
        docx_files = sorted(input_path.glob(pattern))

    if not docx_files:
        raise SystemExit(f"No DOCX files found at: {input_path}")

    for docx in docx_files:
        output_md = docx.parent / f"{docx.stem}.md" if args.output_same_folder else output_dir / f"{docx.stem}.md"
        docx_to_markdown(docx, output_md)
        print(f"Wrote Markdown: {output_md}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())