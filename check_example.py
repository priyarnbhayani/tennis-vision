"""Check one notebook helper without running the training or inference cells."""
from __future__ import annotations

import ast
import json
from pathlib import Path
import re

notebook = Path(__file__).parent / "notebooks" / '00_sanity_check_data.ipynb'
wanted = ['uniform_sample_indices']
for cell in json.loads(notebook.read_text(encoding="utf-8"))["cells"]:
    source = "".join(cell["source"])
    if cell["cell_type"] != "code" or not any("def " + n + "(" in source for n in wanted):
        continue
    source = "\n".join(line for line in source.splitlines() if not line.lstrip().startswith(("%", "!")))
    for node in ast.parse(source).body:
        if isinstance(node, ast.FunctionDef) and node.name in wanted:
            exec(compile(ast.Module([node], []), notebook.name, "exec"))
            wanted.remove(node.name)
assert not wanted, wanted

assert uniform_sample_indices(0, 4) == []
assert uniform_sample_indices(2, 4) == [0, 1, 1, 1]
import numpy as np
assert uniform_sample_indices(5, 3) == [0, 2, 4]
print("Passed")
