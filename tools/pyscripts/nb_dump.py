"""Throwaway helper: list code cells in notebook 01 that contain savefig calls."""

import json
from pathlib import Path

nb_path = Path("notebooks/01_data_understanding.ipynb")
nb = json.loads(nb_path.read_text(encoding="utf-8"))

out_path = Path("nb_dump.txt")
with out_path.open("w", encoding="utf-8") as f:
    for i, cell in enumerate(nb["cells"]):
        src = "".join(cell.get("source", []))
        if cell["cell_type"] == "code" and ("savefig" in src or "fig_path" in src):
            f.write(f"--- CELL {i} ({cell['cell_type']}) ---\n")
            f.write(src)
            f.write("\n\n")
print(f"Wrote {out_path.resolve()}")
