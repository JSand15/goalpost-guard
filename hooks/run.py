import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from core.ic_core.hookio import safe_main
from hooks.tamper import handle as tamper
from hooks.record import handle as record
from hooks.claims_gate import handle as claims
if __name__=="__main__":
    try: inp=json.loads(sys.stdin.read() or "{}")
    except Exception: inp={}
    mode=sys.argv[1] if len(sys.argv)>1 else "record"
    safe_main({"tamper":tamper,"record":record,"claims":claims}.get(mode,record),Path(__import__("os").environ.get("CLAUDE_PLUGIN_DATA") or "/tmp")/"goalpost-guard")
