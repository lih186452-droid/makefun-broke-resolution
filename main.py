import os
from pathlib import Path

line = "Jan 1. I resolved to stop saying yes to everything. At 9, Brenda asked me to be her plus-one at a wedding. At 10, I found out whose. Ours."
assert len(line) <= 160
output = Path(os.environ.get("OUTPUT_DIR", "/output"))
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(line + "\n", encoding="utf-8")
