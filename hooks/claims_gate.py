from core.ic_core.hookio import allow,block,loop_guarded
from core.ic_core.ledger import read,session_ledger
from core.ic_core.claims import extract_claims

def handle(i):
    if loop_guarded(i,max_blocks=2): return allow()
    if not extract_claims(i.get("last_assistant_message") or ""): return allow()
    rows=read(session_ledger(i,"goalpost-guard"))
    edits=[x for x in rows if x.get("kind")=="edit" and not x.get("is_test")]
    tests=[x for x in rows if x.get("kind")=="command" and "test" in x.get("tags",[])]
    if not edits: return allow()
    if not tests or tests[-1].get("ts","")<edits[-1].get("ts",""): return block("goalpost-guard: no test command ran after the last code edit. Run the tests or report that they were not run.")
    if not tests[-1].get("ok"): return block("goalpost-guard: the last test run failed. Fix it or report the failure plainly.")
    return allow()
