"""Run every live test suite one after the other and summarise: needs Solid Edge running.

    .venv\\Scripts\\python tests\\run_all.py [--in-process] [--only a,b] [--skip a,b] [--timeout SECONDS]
                                           [--logs DIR] [--failfast] [--list]

Each suite runs in its own process (by default with --stdio, so the server is launched the way an MCP client
launches it) and writes a log. Afterwards the runner prints a table (checks passed / failed, time) and the failing
checks of each suite with the log path. Between suites it checks that Solid Edge is still running and that no
document was left open; it never closes or saves anything itself.

Suite names may be given with or without the "test_" prefix. Exit code: number of suites that did not pass.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TRAINING = os.path.join(ROOT, "scratchpad", "Training")

# cheapest first, so a broken setup shows up within seconds
SUITES = [
    ("test_tools", "tool sets, compact schemas, argument checks (no Solid Edge needed)"),
    ("test_worker", "stuck calls, dialog boxes, error texts, screenshot file checks (no Solid Edge needed)"),
    ("test_live", "read-only tools on the active document"),
    ("test_modeling", "bracket: extrudes, revolve, rounds, chamfers, variables, export"),
    ("test_features", "holes, patterns, mirror copies (exact volumes)"),
    ("test_faces", "features sketched on faces, associativity"),
    ("test_shapes", "shell, draft, rib, loft (polygons, guides), sweep (several sections)"),
    ("test_part_extras", "helix, thin-wall extrudes, pattern edits, sketch redraws"),
    ("test_sync", "synchronous parts: 3D dimensions, face moves, sync features, guards"),
    ("test_editing", "feature info, edit, rename, reorder, rollback"),
    ("test_sketch_dims", "driving sketch dimensions, edits via variables"),
    ("test_assembly", "place parts, mates/aligns/axial relations"),
    ("test_assembly_advanced", "interference, assembly patterns, subassembly faces, angle/tangent"),
    ("test_assembly_extras", "rigid sets, centre-plane/gear relations, subassembly interference, curve patterns"),
    ("test_physical", "materials, mass/cog/inertia, assembly totals, clearances"),
    ("test_draft", "drawing views, dimensions, sheets, PDF/DXF"),
    ("test_drawing_content", "sections, centre marks, detail dims, properties, parts list"),
    ("test_drawing_extras", "hole callouts/tables, revolved/broken-out sections, parts list options"),
    ("test_drawing_layout", "dimension sides, free-space view placement, balloons, parts list order"),
    ("test_readouts", "exact boxes, field names, hole and pattern info, sheets, balloon counts, section read-outs"),
    ("test_messages", "error messages, inspect by name, run_python results, conventions, response sizes"),
    ("test_clean_reads", "reads, screenshots and exports leave saved documents unchanged; image exports"),
    ("test_real_files", "read-only tools on the Siemens training files"),
]
FAIL_LINE = re.compile(r"^\s*\[FAIL\]")
OK_LINE = re.compile(r"^\s*\[ok\]")
FAILURES = re.compile(r"^FAILURES:\s*(\d+)", re.M)


def _app():
    """Late-bound Solid Edge Application, or None if it isn't running."""
    import pythoncom
    import win32com.client.dynamic
    try:
        unk = pythoncom.GetActiveObject("SolidEdge.Application")
    except pythoncom.com_error:
        return None
    return win32com.client.dynamic.Dispatch(unk.QueryInterface(pythoncom.IID_IDispatch))


def _open_documents():
    """Names of the open documents, or None if Solid Edge is not running (or not responding)."""
    import pythoncom
    pythoncom.CoInitialize()
    try:
        app = _app()
        if app is None:
            return None
        docs = app.Documents
        return [docs.Item(i).Name for i in range(1, docs.Count + 1)]
    except pythoncom.com_error:
        return None


def _kill_tree(pid: int):
    subprocess.run(["taskkill", "/T", "/F", "/PID", str(pid)], capture_output=True)


def _names(arg: str) -> list[str]:
    out = []
    for n in arg.split(","):
        n = n.strip()
        if n:
            out.append(n if n.startswith("test_") else "test_" + n)
    return out


def run_suite(name: str, stdio: bool, timeout: float, log_path: str) -> dict:
    cmd = [sys.executable, os.path.join(HERE, name + ".py")] + (["--stdio"] if stdio else [])
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"}
    t = time.time()
    with open(log_path, "w", encoding="utf-8") as log:
        p = subprocess.Popen(cmd, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, env=env)
        try:
            code = p.wait(timeout=timeout)
            timed_out = False
        except subprocess.TimeoutExpired:
            _kill_tree(p.pid)
            code, timed_out = None, True
    dt = time.time() - t
    with open(log_path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    fails = []
    for i, ln in enumerate(lines):
        if FAIL_LINE.match(ln):
            detail = lines[i + 1].strip() if i + 1 < len(lines) and not lines[i + 1].lstrip().startswith("[") else ""
            fails.append(ln.strip() + (f"\n      {detail[:300]}" if detail else ""))
    m = FAILURES.findall("\n".join(lines))
    reported = int(m[-1]) if m else None
    if timed_out:
        status = "TIMEOUT"
    elif reported is None:
        status = "ERROR"   # crashed before its summary line
    elif reported == 0 and code == 0:
        status = "PASS"
    else:
        status = "FAIL"
    tail = [ln for ln in lines[-15:] if ln.strip()] if status in ("ERROR", "TIMEOUT") else []
    return {"name": name, "status": status, "seconds": dt, "ok": sum(bool(OK_LINE.match(ln)) for ln in lines),
            "failed": reported if reported is not None else len(fails), "fails": fails, "tail": tail,
            "log": log_path}


def main(argv: list[str]) -> int:
    def opt(flag, default=None):
        return argv[argv.index(flag) + 1] if flag in argv else default

    if "--list" in argv:
        for n, desc in SUITES:
            print(f"{n:22} {desc}")
        return 0
    known = [n for n, _ in SUITES]
    only, skip = _names(opt("--only", "")), _names(opt("--skip", ""))
    unknown = [n for n in only + skip if n not in known]
    if unknown:
        sys.exit(f"unknown suite(s) {unknown}; see --list")
    chosen = [n for n in known if (not only or n in only) and n not in skip]
    stdio = "--in-process" not in argv
    timeout = float(opt("--timeout", 900))
    logs = opt("--logs") or os.path.join(tempfile.gettempdir(), "se_mcp_test_logs", time.strftime("%Y%m%d-%H%M%S"))
    os.makedirs(logs, exist_ok=True)

    before = _open_documents()
    if before is None:
        sys.exit("Solid Edge is not running (or not responding): start it first")
    print(f"Solid Edge open documents: {before or 'none'}")
    print(f"{len(chosen)} suite(s), {'stdio' if stdio else 'in-process'}, timeout {timeout:g} s, logs in {logs}\n")

    results = []
    for name in chosen:
        if name == "test_live" and not before:
            results.append({"name": name, "status": "SKIP", "note": "needs an open document"})
            print(f"{name:22} SKIP (needs an open document)")
            continue
        if name == "test_real_files" and not os.path.isdir(TRAINING):
            results.append({"name": name, "status": "SKIP", "note": "scratchpad/Training missing"})
            print(f"{name:22} SKIP (copy the training files to scratchpad/Training, see its docstring)")
            continue
        print(f"{name:22} ", end="", flush=True)
        r = run_suite(name, stdio, timeout, os.path.join(logs, name + ".log"))
        after = _open_documents()
        if after is None:
            r["status"], r["note"] = "ERROR", "Solid Edge stopped responding"
        else:
            left = [d for d in after if d not in before]
            if left:
                r["note"] = f"left open: {left}"
                if r["status"] == "PASS":
                    r["status"] = "FAIL"
        results.append(r)
        print(f"{r['status']:7} {r['ok']:4} ok {r['failed']:3} failed {r['seconds']:6.1f} s"
              + (f"  ({r['note']})" if r.get("note") else ""), flush=True)
        if r["status"] == "TIMEOUT":
            print("    timed out: a modal dialog in Solid Edge may be blocking COM; check its window")
        if after is None:
            print("Stopping: Solid Edge is not responding.")
            break
        if "--failfast" in argv and r["status"] != "PASS":
            break

    bad = [r for r in results if r["status"] not in ("PASS", "SKIP")]
    total = sum(r.get("seconds", 0) for r in results)
    print(f"\n{len(results) - len(bad)}/{len(results)} suites passed or skipped in {total:.0f} s")
    for r in bad:
        print(f"\n--- {r['name']}: {r['status']}" + (f" ({r['note']})" if r.get("note") else "")
              + (f"\n    log: {r['log']}" if r.get("log") else ""))
        for f in r.get("fails", [])[:20]:
            print("  " + f)
        if len(r.get("fails", [])) > 20:
            print(f"  ... {len(r['fails']) - 20} more")
        for ln in r.get("tail", []):
            print("  | " + ln)
    return len(bad)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
