r"""Sweep repository evidence relevant to Customer Churn Prediction ML work-item closure.

Verifies the disk state cited by WI strict-closure sections so an agent or reviewer
can confirm that a WI is actually closed in code, not just ticked in markdown.

Usage:
    .\.venv\Scripts\python.exe tools\pyscripts\verify_workitem_evidence.py
    .\.venv\Scripts\python.exe tools\pyscripts\verify_workitem_evidence.py --phase 1
    .\.venv\Scripts\python.exe tools\pyscripts\verify_workitem_evidence.py --phase 2 --no-shape

Checks performed (each can be limited by --phase):
    Phase 1 — scaffolding files, folder structure, notebooks present, raw dataset
              shape, raw dataset SHA-256 (immutability anchor), reports outline
              and PDF.
    Phase 2 — notebook 01 / 02 section headings, code-pattern presence (key API
              calls referenced by WI strict-closure checklists), interim cleaned
              dataset shape and integrity, data dictionary row count.

Exit code is 0 if every recorded check passes, 1 otherwise. Failures print
"[MISS]" or "[FAIL]" lines that an agent can scrape.

Designed to run from the repository root.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import sys
from pathlib import Path
from typing import Iterable

import pandas as pd

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

EXIT_OK = 0
EXIT_FAIL = 1

RAW_DATASET_SHA256 = "71B73CE3A698040BE84C3570CAA596B6A1B8FF38FAB4B933926B65CFC74BA1CB"
RAW_DATASET_SHAPE = (7043, 21)
INTERIM_DATASET_SHAPE = (7032, 20)


def fmt_status(ok: bool) -> str:
    return "[OK]  " if ok else "[MISS]"


def check_paths(paths: Iterable[str]) -> bool:
    all_ok = True
    for p in paths:
        exists = Path(p).exists()
        size_kb = round(Path(p).stat().st_size / 1024, 1) if exists else 0
        suffix = f"  {size_kb} KB" if exists else ""
        print(f"  {fmt_status(exists)} {p}{suffix}")
        all_ok = all_ok and exists
    return all_ok


def check_phase1_scaffolding() -> bool:
    print("=== A. Top-level scaffolding files (WI-001, WI-002, WI-003, WI-007) ===")
    return check_paths(
        [
            "pyproject.toml",
            "uv.lock",
            ".python-version",
            ".gitignore",
            ".gitattributes",
            "LICENSE",
            "README.md",
        ]
    )


def check_phase1_folders() -> bool:
    print("\n=== B. Folder structure (WI-004) ===")
    return check_paths(
        [
            "data/01-raw",
            "data/02-interim",
            "data/03-processed",
            "models",
            "notebooks",
            "reports",
            "reports/figures",
            "src/data_preprocessing",
            "src/feature_engineering",
            "src/modeling",
            "src/evaluation",
            "tests",
            "docs",
            "tools",
        ]
    )


def check_phase1_notebooks() -> bool:
    print("\n=== C. Notebook scaffolding (WI-005) ===")
    return check_paths(
        [
            "notebooks/01_data_understanding.ipynb",
            "notebooks/02_data_preprocessing.ipynb",
            "notebooks/03_feature_engineering.ipynb",
            "notebooks/04_model_building.ipynb",
            "notebooks/05_model_evaluation.ipynb",
            "notebooks/final_consolidated.ipynb",
        ]
    )


def check_phase1_dataset() -> bool:
    print("\n=== D. Raw dataset (WI-006) ===")
    paths_ok = check_paths(
        [
            "data/01-raw/Telco_customer_churn.xlsx",
            "data/01-raw/References.md",
        ]
    )
    if not paths_ok:
        return False

    raw_xlsx = Path("data/01-raw/Telco_customer_churn.xlsx")
    sha = hashlib.sha256(raw_xlsx.read_bytes()).hexdigest().upper()
    sha_ok = sha == RAW_DATASET_SHA256
    print(f"  {fmt_status(sha_ok)} SHA-256 matches immutability anchor")
    if not sha_ok:
        print(f"         expected: {RAW_DATASET_SHA256}")
        print(f"         actual:   {sha}")

    df_raw = pd.read_excel(raw_xlsx)
    shape_ok = df_raw.shape == RAW_DATASET_SHAPE
    print(f"  {fmt_status(shape_ok)} Raw shape {df_raw.shape} == expected {RAW_DATASET_SHAPE}")

    return paths_ok and sha_ok and shape_ok


def check_phase1_reports() -> bool:
    print("\n=== E. Reports + outline (WI-007, WI-008, WI-011) ===")
    return check_paths(
        [
            "reports/final-report-outline.md",
            "reports/final-report-outline.pdf",
            "reports/data-dictionary.md",
            "reports/data-dictionary.xlsx",
        ]
    )


def check_phase1_ci_artifacts() -> bool:
    print("\n=== F. CI artifacts / Python modules (WI-003, WI-009) ===")
    return check_paths(
        [
            "src/__init__.py",
            "src/data_preprocessing/preprocess.py",
            "src/data_preprocessing/data_contract.py",
            "src/modeling/pipeline.py",
            "tests",
        ]
    )


def _notebook_headings(path: Path) -> list[tuple[int, str]]:
    nb = json.loads(path.read_text(encoding="utf-8"))
    headings: list[tuple[int, str]] = []
    for i, cell in enumerate(nb.get("cells", [])):
        if cell.get("cell_type") != "markdown":
            continue
        source = cell.get("source") or []
        if not source:
            continue
        first = source[0] if isinstance(source, list) else str(source).splitlines()[0]
        first = first.strip()
        if first.startswith(("# ", "## ", "### ")):
            headings.append((i, first))
    return headings


def _notebook_has_patterns(path: Path, patterns: list[str]) -> dict[str, bool]:
    nb = json.loads(path.read_text(encoding="utf-8"))
    found = {p: False for p in patterns}
    for cell in nb.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        src = "".join(cell.get("source", []))
        for p in patterns:
            if p in src:
                found[p] = True
    return found


def check_phase2_notebook_sections() -> bool:
    print("\n=== G. Notebook 01 section headings (WI-010..WI-021) ===")
    for idx, heading in _notebook_headings(Path("notebooks/01_data_understanding.ipynb")):
        print(f"  cell {idx:>3}: {heading}")
    print("\n=== H. Notebook 02 section headings (WI-013..WI-017) ===")
    for idx, heading in _notebook_headings(Path("notebooks/02_data_preprocessing.ipynb")):
        print(f"  cell {idx:>3}: {heading}")
    return True


def check_phase2_code_patterns() -> bool:
    print("\n=== I. Notebook 01 code-pattern presence ===")
    patterns_nb01 = [
        ".shape",
        ".head(",
        ".info(",
        ".describe(",
        ".dtypes",
        "isnull().sum()",
        '(df == " ")',
        ".duplicated()",
        ".value_counts()",
        "kagglehub.dataset_download",
        "savefig",
        "sns.heatmap",
    ]
    found = _notebook_has_patterns(Path("notebooks/01_data_understanding.ipynb"), patterns_nb01)
    all_ok = True
    for p, ok in found.items():
        print(f"  {fmt_status(ok)} {p}")
        all_ok = all_ok and ok

    print("\n=== J. Notebook 02 code-pattern presence ===")
    patterns_nb02 = [
        "coerce_total_charges",
        "encode_target_binary",
        ".duplicated()",
        ".isnull()",
        ".to_csv",
        ".dtypes",
    ]
    found = _notebook_has_patterns(Path("notebooks/02_data_preprocessing.ipynb"), patterns_nb02)
    for p, ok in found.items():
        print(f"  {fmt_status(ok)} {p}")
        all_ok = all_ok and ok

    return all_ok


def check_phase2_interim_dataset() -> bool:
    print("\n=== K. Interim cleaned dataset (WI-013, WI-014, WI-015, WI-016, WI-017) ===")
    path = Path("data/02-interim/telco_cleaned.csv")
    if not path.exists():
        print(f"  {fmt_status(False)} {path} missing")
        return False

    df = pd.read_csv(path)
    shape_ok = df.shape == INTERIM_DATASET_SHAPE
    print(f"  {fmt_status(shape_ok)} Shape {df.shape} == expected {INTERIM_DATASET_SHAPE}")

    tc_ok = df["TotalCharges"].dtype.kind == "f"
    print(f"  {fmt_status(tc_ok)} TotalCharges dtype is float ({df['TotalCharges'].dtype})")

    nulls = int(df.isnull().sum().sum())
    nulls_ok = nulls == 0
    print(f"  {fmt_status(nulls_ok)} Total null cells = {nulls}")

    churn_vals = sorted(df["Churn"].unique().tolist())
    churn_ok = churn_vals == [0, 1]
    print(f"  {fmt_status(churn_ok)} Churn unique values = {churn_vals}")

    return shape_ok and tc_ok and nulls_ok and churn_ok


def check_phase2_data_dictionary() -> bool:
    print("\n=== L. Data dictionary (WI-011) ===")
    path = Path("reports/data-dictionary.xlsx")
    if not path.exists():
        print(f"  {fmt_status(False)} {path} missing")
        return False

    dd = pd.read_excel(path)
    expected_cols = ["Column", "Meaning", "Type", "Role", "Notes"]
    rows_ok = len(dd) == 21
    cols_ok = list(dd.columns) == expected_cols
    print(f"  {fmt_status(rows_ok)} Row count = {len(dd)} (expected 21)")
    print(f"  {fmt_status(cols_ok)} Columns = {list(dd.columns)}")
    print(f"         expected: {expected_cols}")
    return rows_ok and cols_ok


def check_phase2_figures() -> bool:
    print("\n=== M. EDA figures (WI-012, WI-018, WI-019, WI-020, WI-021) ===")
    required = [
        "reports/figures/churn_target_distribution.png",
        "reports/figures/univariate_numerical.png",
        "reports/figures/univariate_senior_citizen.png",
        "reports/figures/categorical_eda_contract.png",
        "reports/figures/categorical_eda_internetservice.png",
        "reports/figures/categorical_eda_paymentmethod.png",
        "reports/figures/categorical_eda_phoneservice.png",
        "reports/figures/categorical_eda_techsupport.png",
    ]
    return check_paths(required)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--phase",
        choices=["1", "2", "all"],
        default="all",
        help="Which phase to verify (default: all).",
    )
    parser.add_argument("--no-shape", action="store_true", help="Skip slow dataset shape checks.")
    args = parser.parse_args()

    results: list[bool] = []

    if args.phase in {"1", "all"}:
        results.append(check_phase1_scaffolding())
        results.append(check_phase1_folders())
        results.append(check_phase1_notebooks())
        if not args.no_shape:
            results.append(check_phase1_dataset())
        results.append(check_phase1_reports())
        results.append(check_phase1_ci_artifacts())

    if args.phase in {"2", "all"}:
        results.append(check_phase2_notebook_sections())
        results.append(check_phase2_code_patterns())
        if not args.no_shape:
            results.append(check_phase2_interim_dataset())
            results.append(check_phase2_data_dictionary())
        results.append(check_phase2_figures())

    print()
    if all(results):
        print(f"=== SUMMARY: ALL {len(results)} CHECK GROUPS PASSED ===")
        return EXIT_OK

    failed = [i for i, ok in enumerate(results, 1) if not ok]
    print(f"=== SUMMARY: {len(failed)} of {len(results)} CHECK GROUPS FAILED (groups {failed}) ===")
    return EXIT_FAIL


if __name__ == "__main__":
    sys.exit(main())
