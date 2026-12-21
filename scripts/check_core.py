from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
v=(root/"core/VERSION").read_text().strip()
actual=(root/"core/ic_core/__init__.py").read_text().split('"')[1]
if v!=actual: print(f"version mismatch: {v} != {actual}"); sys.exit(1)
print(f"core snapshot {v}: OK")
