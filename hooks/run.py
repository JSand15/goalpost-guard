import os,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from core.ic_core.hookio import safe_main
from core.ic_core.ledger import event_from_hook,append,session_ledger
def main(inp):
    append(session_ledger(inp,"goalpost-guard"),event_from_hook(inp))
safe_main(main,Path(os.environ.get("CLAUDE_PLUGIN_DATA") or "/tmp")/"goalpost-guard")
