"""
Stage 4 — coverage gap analysis of the pruned suite: API for the frontend.

Reads stage4/coverage_report.json (written by stage4/coverage_gaps.py) and can re-run it.
    GET  /stage4/overview    totals, per tool, per kind, per project, project -> file tree
    GET  /stage4/functions   functions under test with their coverage for one tool and
                             their source, line by line (covered / missing / partial)
    POST /stage4/run         start coverage_gaps.py in the background
    GET  /stage4/status      progress of that run
"""
from __future__ import annotations

import json
import subprocess
import sys
import threading
import time
from collections import deque
from functools import lru_cache
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, HTTPException

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "stage4"
SCRIPT = OUT_DIR / "coverage_gaps.py"
REPORT = OUT_DIR / "coverage_report.json"
# coverage_gaps.py imports coverage.py, which lives in the library venv
LIB_PY = ROOT / "backend" / ".venv-libs" / "bin" / "python"

router = APIRouter(prefix="/stage4", tags=["stage4"])

_run = {"running": False, "started": None, "finished": None, "returncode": None,
        "log": deque(maxlen=40)}


@lru_cache(maxsize=2)
def _load(mtime: float) -> dict:
    r = json.loads(REPORT.read_text())
    r["_functions"] = [
        {**fn, "project": p["project"], "kind": p["kind"], "file": fl["file"], "path": fl["path"]}
        for p in r["projects"] for fl in p["files"] for fn in fl["functions"]]
    return r


def _report() -> dict:
    if not REPORT.exists():
        raise HTTPException(404, "Stage 4 has not been run yet. Click 'Run Stage 4'.")
    return _load(REPORT.stat().st_mtime)


@lru_cache(maxsize=256)
def _source_lines(path: str) -> list[str]:
    return (ROOT / path).read_text(encoding="utf-8", errors="replace").splitlines()


@router.get("/overview")
def overview():
    r = _report()
    tree = [{"project": p["project"], "name": p["name"], "kind": p["kind"], "summary": p["summary"],
             "files": [{"file": fl["file"], "path": fl["path"], "summary": fl["summary"],
                        "whole_file": fl["whole_file"], "functions": len(fl["functions"])}
                       for fl in p["files"]]}
            for p in r["projects"]]
    return {
        "generated_at": r["generated_at"], "method": r["method"], "settings": r["settings"],
        "runtime_seconds": r["runtime_seconds"], "from_cache": r.get("from_cache", False),
        "totals": r["totals"], "per_tool": r["per_tool"], "per_kind": r["per_kind"],
        "per_project": r["per_project"], "functions_not_found": r["functions_not_found"],
        "modules_not_ok": r["modules_not_ok"][:200], "modules_not_ok_count": len(r["modules_not_ok"]),
        "tree": tree,
    }


def _gap_size(c: dict) -> int:
    return (c["statements"] - c["covered"]) + (c["branches"] - c["branches_covered"])


@router.get("/functions")
def functions(tool: str = "any", project: Optional[str] = None, file: Optional[str] = None,
              status: Optional[str] = "gaps", sort: str = "gap", q: Optional[str] = None,
              offset: int = 0, limit: int = 10):
    """
    status: gaps (partial + uncovered, default) | full | partial | uncovered | all
    sort:   gap (most missed lines + branches first) | coverage (lowest first) | name
    """
    r = _report()
    if tool not in {t["tool"] for t in r["per_tool"]}:
        raise HTTPException(400, f"unknown tool {tool}")
    fs = []
    for fn in r["_functions"]:
        c = fn["coverage"].get(tool)
        if c is None or (project and fn["project"] != project) or (file and fn["file"] != file):
            continue
        if q and q.lower() not in fn["function"].lower():
            continue
        if status == "gaps" and c["status"] not in ("partial", "uncovered"):
            continue
        if status not in (None, "", "all", "gaps") and c["status"] != status:
            continue
        fs.append(fn)
    key = {"gap": lambda f: (-_gap_size(f["coverage"][tool]), f["id"]),
           "coverage": lambda f: (f["coverage"][tool]["line_pct"] if f["coverage"][tool]["line_pct"] is not None
                                  else 101, f["coverage"][tool]["branch_pct"] or 0, f["id"]),
           "name": lambda f: f["id"]}.get(sort)
    if key is None:
        raise HTTPException(400, f"unknown sort {sort}")
    fs.sort(key=key)

    out = []
    for fn in fs[offset:offset + limit]:
        c = fn["coverage"][tool]
        src = _source_lines(fn["path"])
        missing, partial = set(c["missing_lines"]), set(c["partial_lines"])
        stmts = set(fn["statement_lines"])
        own = c.get("own") or {}
        own_missing = set(own.get("missing_lines", []))
        lines = []
        doc = fn.get("docstring")
        for ln in range(fn["def_line"], fn["end"] + 1):
            if doc and doc[0] < ln <= doc[1]:
                continue                          # docstring shown as its first line only
            if doc and ln == doc[0] and doc[1] > doc[0]:
                lines.append({"n": ln, "text": src[ln - 1], "state": None, "indirect": False,
                              "folded": doc[1] - doc[0]})
                continue
            state = ("missing" if ln in missing else "partial" if ln in partial
                     else "covered" if ln in stmts else None)
            lines.append({"n": ln, "text": src[ln - 1] if ln <= len(src) else "", "state": state,
                          # covered by the suite only through some other function's test
                          "indirect": bool(own) and ln in stmts and ln not in missing and ln in own_missing})
        branches = [{"from": a, "to": b if b > 0 else None} for a, b in c["missing_branches"]]
        out.append({k: fn[k] for k in ("id", "function", "project", "kind", "file", "path", "level",
                                        "complexity", "def_line", "start", "end")}
                   | {"coverage": {k: v for k, v in c.items() if k not in ("missing_branches",)},
                      "missing_branches": branches, "lines": lines,
                      "by_tool": {t: {k: fn["coverage"][t][k] for k in ("line_pct", "branch_pct", "status")}
                                  for t in fn["coverage"]}})
    return {"total": len(fs), "offset": offset, "limit": limit, "functions": out}


def _worker(cmd):
    try:
        proc = subprocess.Popen(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        for line in proc.stdout:
            _run["log"].append(line.rstrip())
        _run["returncode"] = proc.wait()
    finally:
        _run["running"] = False
        _run["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
        _source_lines.cache_clear()


@router.post("/run")
def run():
    if _run["running"]:
        raise HTTPException(409, "Stage 4 is already running")
    python = str(LIB_PY) if LIB_PY.exists() else sys.executable
    _run.update(running=True, started=time.strftime("%Y-%m-%d %H:%M:%S"), finished=None, returncode=None)
    _run["log"].clear()
    threading.Thread(target=_worker, args=([python, str(SCRIPT)],), daemon=True).start()
    return status()


@router.get("/status")
def status():
    return {k: (list(v) if isinstance(v, deque) else v) for k, v in _run.items()}
