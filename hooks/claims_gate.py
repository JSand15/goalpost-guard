from core.ic_core.hookio import allow,block,killed,loop_guarded
from core.ic_core.ledger import read,session_ledger
from core.ic_core.claims import extract_claims
def handle(inp):
    if killed("GOALPOST_OFF") or killed("GOALPOST_CLAIMS_OFF"): return allow()
    claims=[c for c in extract_claims(inp.get("last_assistant_message") or "") if c.family in {"tests_pass","fixed","done","works","builds","verified"}]
    if not claims or loop_guarded(inp,max_blocks=2): return allow()
    rows=read(session_ledger(inp,"goalpost-guard"))
    edits=[e for e in rows if e.get("kind")=="edit" and not e.get("is_test")]
    tests=[e for e in rows if e.get("kind")=="command" and "test" in e.get("tags",[])]
    if not edits: return allow()
    le=edits[-1]
    if not tests: return block("goalpost-guard: no test command ran after the last code edit. Run the tests or say plainly that they were not run.")
    lt=tests[-1]
    if lt.get("ts","")<le.get("ts",""): return block("goalpost-guard: no test command ran after the last code edit. Run the tests or say plainly that they were not run.")
    if not lt.get("ok"): return block("goalpost-guard: the last test run failed. Fix it or report the failure plainly.")
    return allow()
