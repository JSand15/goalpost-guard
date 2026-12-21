from core.ic_core.ledger import append,event_from_hook,session_ledger,prune

def handle(i):
    try:
        p=session_ledger(i,"goalpost-guard")
        if i.get("hook_event_name")=="SessionStart": prune(p.parent,14)
        append(p,event_from_hook(i))
    except Exception:
        return
