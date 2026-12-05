"""
Stage 2 — AST semantic redundancy: API for the frontend.

Reads the outputs of stage2/ast_prune.py and can re-run it.
    GET  /stage2/overview   totals, per tool, per project, cross-tool overlap
    GET  /stage2/groups     groups of matching tests, with their source code
    POST /stage2/run        run ast_prune.py again
"""
from __future__ import annotations

import ast
import json
import subprocess
import sys
import time
import warnings
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, HTTPException

ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = ROOT / "generated_tests"
OUT_DIR = ROOT / "stage2"
SCRIPT = OUT_DIR / "ast_prune.py"
REPORT = OUT_DIR / "stage2_redundancy_report.json"

router = APIRouter(prefix="/stage2", tags=["stage2"])


@lru_cache(maxsize=2)
def _load(mtime: float) -> dict:
    report = json.loads(REPORT.read_text())
    # group tests: (module, level signature) -> members, in file order
    groups = {"L2": defaultdict(list), "L3": defaultdict(list)}
    for t in report["tests"]:
        module = t["id"].split("::", 1)[0]
        for lvl in groups:
            groups[lvl][(module, t["sig"][lvl])].append(t)
    report["_groups"] = {lvl: [m for m in g.values() if len(m) > 1] for lvl, g in groups.items()}
    return report


def _report() -> dict:
    if not REPORT.exists():
        raise HTTPException(404, "Stage 2 has not been run yet. Click 'Run Stage 2'.")
    return _load(REPORT.stat().st_mtime)


@lru_cache(maxsize=512)
def _module_sources(module: str) -> dict:
    """function name (Class::name for methods) -> source code."""
    src = (TESTS_DIR / module).read_text()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        tree = ast.parse(src)
    out = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out[node.name] = node
        elif isinstance(node, ast.ClassDef):
            for sub in node.body:
                if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    out[f"{node.name}::{sub.name}"] = sub
    lines = src.splitlines()
    res = {}
    for name, fn in out.items():
        start = min([fn.lineno] + [d.lineno for d in fn.decorator_list])
        res[name] = "\n".join(lines[start - 1:fn.end_lineno])
    return res


def _member(t: dict) -> dict:
    module, rest = t["id"].split("::", 1)
    func, case = (rest.split("[", 1) + [None])[:2]
    code = _module_sources(module).get(func, "")
    return {
        "id": t["id"], "func": func,
        "case": int(case.rstrip("]")) if case else None,
        "line": t["line"], "status": t["status"],
        "duplicate_of": t["duplicate_of"], "code": code,
    }


@router.get("/overview")
def overview():
    r = _report()
    return {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(REPORT.stat().st_mtime)),
        "method": r["method"],
        "totals": r["totals"],
        "per_tool": r["per_tool"],
        "per_project": r["per_project"],
        "cross_tool_overlap_L2": r["cross_tool_overlap_L2"],
        "parse_errors": r["parse_errors"],
        "group_counts": {lvl: len(g) for lvl, g in r["_groups"].items()},
    }


@router.get("/groups")
def groups(level: str = "L2", tool: Optional[str] = None, project: Optional[str] = None,
           offset: int = 0, limit: int = 20):
    """
    level=L2: groups the pruning removed tests from (true semantic duplicates).
    level=L3: groups that only match when literal values are ignored and are NOT
              already an L2 group: same test shape, different inputs (kept).
    """
    if level not in ("L2", "L3"):
        raise HTTPException(400, "level must be L2 or L3")
    r = _report()
    gs = r["_groups"][level]
    if level == "L3":
        gs = [g for g in gs if len({t["sig"]["L2"] for t in g}) > 1]
    gs = [g for g in gs
          if (not tool or g[0]["tool"] == tool) and (not project or g[0]["project"] == project)]
    page = gs[offset:offset + limit]
    return {
        "total": len(gs), "offset": offset, "limit": limit,
        "groups": [{
            "module": g[0]["id"].split("::", 1)[0],
            "tool": g[0]["tool"], "project": g[0]["project"],
            "members": [_member(t) for t in g[:8]],
            "size": len(g),
        } for g in page],
    }


@router.post("/run")
def run():
    proc = subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT,
                          capture_output=True, text=True, timeout=600)
    if proc.returncode != 0:
        raise HTTPException(500, f"ast_prune.py failed:\n{proc.stderr[-3000:]}")
    _module_sources.cache_clear()
    return overview()
