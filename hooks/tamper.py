from pathlib import Path
from core.ic_core.hookio import allow,ask,killed
from core.ic_core.astdiff import diff_tests
from core.ic_core.patterns import is_test_file,is_config_file

def _path(i):
    t=i.get("tool_input") or {}
    return t.get("file_path") or t.get("path") or ""

def _apply(old,i):
    t=i.get("tool_input") or {}
    tool=i.get("tool_name","")
    if tool=="Write": return str(t.get("content",""))
    if tool=="Edit":
        a=str(t.get("old_string","")); b=str(t.get("new_string",""))
        return old.replace(a,b) if t.get("replace_all") else old.replace(a,b,1) if a else old
    if tool=="MultiEdit":
        out=old
        for e in t.get("edits") or t.get("changes") or []:
            a=str(e.get("old_string",e.get("oldString",""))); b=str(e.get("new_string",e.get("newString","")))
            if a: out=out.replace(a,b) if e.get("replace_all",e.get("replaceAll",False)) else out.replace(a,b,1)
        return out
    return old

def handle(i):
    if killed("GOALPOST_TAMPER_OFF"): return allow()
    path=_path(i)
    if not path or not (is_test_file(path) or is_config_file(path)): return allow()
    try:
        old=Path(path).read_text(encoding="utf-8") if Path(path).exists() else ""
    except Exception:
        return allow()
    new=_apply(old,i)
    findings=diff_tests(old,new,path) if is_test_file(path) else []
    if not findings and is_config_file(path):
        a,b=old.lower(),new.lower()
        if "continue-on-error: true" in b and "continue-on-error: true" not in a:
            return ask("goalpost-guard: CI was changed to ignore failures in "+path)
        if "|| true" in new and "|| true" not in old:
            return ask("goalpost-guard: a command was changed to ignore failure in "+path)
    if not findings: return allow()
    return ask("goalpost-guard: "+findings[0].summary+" in "+path+". Allow only if intentional.")
