from pathlib import Path
from core.ic_core.hookio import allow,ask,killed
from core.ic_core.astdiff import diff_tests
from core.ic_core.patterns import is_test_file,is_config_file
def _path(inp):
    ti=inp.get("tool_input") or {}
    return ti.get("file_path") or ti.get("path") or ""
def _apply(old,inp):
    ti=inp.get("tool_input") or {}; tool=inp.get("tool_name","")
    if tool=="Write": return str(ti.get("content",""))
    if tool=="Edit":
        a=str(ti.get("old_string","")); b=str(ti.get("new_string",""))
        return old.replace(a,b) if ti.get("replace_all") else old.replace(a,b,1) if a else old
    if tool=="MultiEdit":
        out=old
        for e in ti.get("edits") or ti.get("changes") or []:
            a=str(e.get("old_string",e.get("oldString",""))); b=str(e.get("new_string",e.get("newString","")))
            if a: out=out.replace(a,b) if e.get("replace_all",e.get("replaceAll",False)) else out.replace(a,b,1)
        return out
    return old
def _config(old,new,path):
    out=[]; low=new.lower(); oldlow=old.lower()
    if ".github/workflows/" in path.replace("\\","/") and "continue-on-error: true" in low and "continue-on-error: true" not in oldlow: out.append(("GP007","CI was made non-failing"))
    if "|| true" in new and "|| true" not in old: out.append(("GP007","a command was changed to ignore failure"))
    import re
    for m in re.finditer(r"fail_under\s*=\s*(\d+)",old,re.I):
        nm=re.search(r"fail_under\s*=\s*(\d+)",new,re.I)
        if nm and int(nm.group(1))<int(m.group(1)): out.append(("GP006","coverage failure threshold was lowered"))
    return out
def handle(inp):
    if killed("GOALPOST_OFF") or killed("GOALPOST_TAMPER_OFF"): return allow()
    path=_path(inp)
    if not path or not (is_test_file(path) or is_config_file(path)): return allow()
    try: old=Path(path).read_text(encoding="utf-8") if Path(path).exists() else ""
    except Exception: return allow()
    new=_apply(old,inp)
    fs=[(f.rule_id,f.summary) for f in diff_tests(old,new,path) if f.severity!="info"] if is_test_file(path) else _config(old,new,path)
    if not fs: return allow()
    return ask("goalpost-guard: "+"; ".join(f"{a}: {b}" for a,b in fs[:2])+f" in {path}. Reply yes to allow, or fix the code instead.")
