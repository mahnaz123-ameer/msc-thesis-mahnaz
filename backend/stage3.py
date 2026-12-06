"""
Stage 3 — mutation validation of structure-only (L3) groups: API for the frontend.

Reads the outputs of stage3/mutation_prune.py and can re-run it.
    GET  /stage3/overview   totals, per tool, per project, verdicts, verification
    GET  /stage3/groups     L3 groups with their decision, kills and source code
    POST /stage3/run        start mutation_prune.py in the background
    GET  /stage3/status     progress of that run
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

from stage2 import _module_sources

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "stage3"
SCRIPT = OUT_DIR / "mutation_prune.py"
REPORT = OUT_DIR / "stage3_redundancy_report.json"

router = APIRouter(prefix="/stage3", tags=["stage3"])

_run = {"running": False, "started": None, "finished": None, "returncode": None,
        "log": deque(maxlen=40)}


@lru_cache(maxsize=2)
def _load(mtime: float) -> dict:
    return json.loads(REPORT.read_text())


def _report() -> dict:
    if not REPORT.exists():
        raise HTTPException(404, "Stage 3 has not been run yet. Click 'Run Stage 3'.")
    return _load(REPORT.stat().st_mtime)


@router.get("/overview")
def overview():
    r = _report()
    return {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(REPORT.stat().st_mtime)),
        "method": r["method"], "settings": r["settings"], "runtime_seconds": r["runtime_seconds"],
        "from_cache": r.get("from_cache", False),
        "totals": r["totals"], "per_tool": r["per_tool"], "per_project": r["per_project"],
        "verdicts": r["verdicts"], "mutants_by_operator": r["mutants_by_operator"],
        "verification": r["verification"], "skipped_modules": r["skipped_modules"],
    }


@router.get("/groups")
def groups(verdict: Optional[str] = None, tool: Optional[str] = None, project: Optional[str] = None,
           offset: int = 0, limit: int = 10):
    """verdict: all_needed | partially_prunable | collapse_to_one | inconclusive (any inconclusive_*)."""
    r = _report()
    gs = [g for g in r["groups"]
          if (not tool or g["tool"] == tool) and (not project or g["project"] == project)
          and (not verdict or g["verdict"] == verdict
               or (verdict == "inconclusive" and g["verdict"].startswith("inconclusive")))]
    out = []
    for g in gs[offset:offset + limit]:
        members = []
        for m in g["members"][:12]:
            func = m["id"].split("::", 1)[1].split("[", 1)[0]
            case = m["id"].rsplit("[", 1)[1].rstrip("]") if m["id"].endswith("]") else None
            reason = (m.get("reason") or "").replace(g["module"] + "::", "") or None
            members.append({**m, "reason": reason, "func": func, "case": int(case) if case is not None else None,
                            "code": _module_sources(g["module"]).get(func, "")})
        out.append({**{k: v for k, v in g.items() if k != "members"}, "members": members})
    return {"total": len(gs), "offset": offset, "limit": limit, "groups": out}


def _worker(cmd):
    try:
        proc = subprocess.Popen(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        for line in proc.stdout:
            _run["log"].append(line.rstrip())
        _run["returncode"] = proc.wait()
    finally:
        _run["running"] = False
        _run["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
        _module_sources.cache_clear()


@router.post("/run")
def run():
    if _run["running"]:
        raise HTTPException(409, "Stage 3 is already running")
    _run.update(running=True, started=time.strftime("%Y-%m-%d %H:%M:%S"), finished=None, returncode=None)
    _run["log"].clear()
    threading.Thread(target=_worker, args=([sys.executable, str(SCRIPT)],), daemon=True).start()
    return status()


@router.get("/status")
def status():
    return {k: (list(v) if isinstance(v, deque) else v) for k, v in _run.items()}
