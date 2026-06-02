"""Throwaway helper: execute notebook 01 in-memory to regenerate EDA figures.

Bypasses nbconvert's pre-flight validation (which trips on a long-standing
missing `name` property in a pre-existing stream output in cell 4). Writes
nothing back to the original notebook; only the figures saved by savefig()
calls inside the notebook code persist as side-effects.
"""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

import nbformat
from nbclient import NotebookClient

NB_PATH = Path("notebooks/01_data_understanding.ipynb")

raw = json.loads(NB_PATH.read_text(encoding="utf-8"))
for cell in raw.get("cells", []):
    if cell.get("cell_type") == "code":
        for out in cell.get("outputs", []):
            # Work around the long-standing missing stream-output `name` field in
            # notebook 01 so NotebookClient can execute the notebook in memory.
            if out.get("output_type") == "stream" and "name" not in out:
                out["name"] = "stdout"

nb = nbformat.reads(json.dumps(raw), as_version=4)
nb_copy = deepcopy(nb)

client = NotebookClient(
    nb_copy,
    timeout=300,
    kernel_name="python3",
    resources={"metadata": {"path": str(NB_PATH.parent.resolve())}},
)
print(f"Executing {NB_PATH} via NotebookClient (in-memory, original untouched)...")
client.execute()
print("Notebook executed successfully.")
