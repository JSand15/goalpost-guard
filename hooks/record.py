import os
from core.ic_core.ledger import append,event_from_hook,session_ledger,prune
def handle(inp):
    try:
        if os.environ.get("GOALPOST_LEDGER_OFF")=="1": return
        p=session_ledger(inp,"goalpost-guard")
        if inp.get("hook_event_name")=="SessionStart": prune(p.parent,14)
        append(p,event_from_hook(inp))
    except Exception: return
