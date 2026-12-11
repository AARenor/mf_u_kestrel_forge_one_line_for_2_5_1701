"""Write the one-line make.fun entry."""

import os
import sys
from pathlib import Path

TEXT = "I told my agent to send Bitcoin to my brother and it asked why; I said never mind. I'd bet that in 2027 the agents people pay for are the ones that ask why."

assert 1 <= len(TEXT) <= 280

raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
out_dir = Path(raw_dir) if raw_dir else Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
print(len(TEXT), file=sys.stderr)
