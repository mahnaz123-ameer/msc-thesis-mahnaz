#!/usr/bin/env python3
"""
Stage 3 — targeted mutation validation of structure-only (L3) near-duplicates.

Stage 2 removed only true semantic duplicates (L2). It also listed, in
stage2/stage2_l3_groups.json, every group of tests in one module that have the
same structure but different inputs (same L3, different L2 signatures). The
AST cannot tell whether such tests are redundant: ``f(2) == 4`` and
``f(0) == 0`` look alike but may exercise different behaviour. Stage 3 decides
with mutation testing.

Pipeline (per test module that has at least one L3 group)
---------------------------------------------------------
1. Mutants   The function under test (from stage1/dataset.json) is mutated
             with standard first-order operators (see OPERATORS below). At
             most --max-mutants per function, picked with a fixed seed when
             there are more; duplicates and no-op mutants are dropped.
2. Run       The test module is run with pytest once on the original code
             (baseline) and once per mutant. The mutated module is loaded by
             an import hook in a pytest plugin, so research_projects/ is never
             edited. For every test case (parametrize cases separately) the
             outcome is recorded, giving a kill matrix test x mutant.
             A test "kills" a mutant if it passes on the original and fails
             (fails, errors or times out) on the mutant. A mutant that breaks
             module import or hangs the whole run is killed by every test.
3. Decide    Per L3 group, among the members Stage 2 kept that pass on the
             original code: greedily choose the fewest members whose kills
             cover every mutant killed by any member of the group (most new
             kills first, then most kills, then file order). Those are kept;
             every other member's kills are a subset of the kept ones' and it
             is marked SAFE TO PRUNE. The criterion is local to the group, so
             the module's set of killed mutants cannot shrink.
             No pruning when it cannot be justified:
               - fewer than two members pass on the original code;
               - no member kills any mutant (no evidence either way);
               - no valid mutant could be generated for the function.
4. Write     stage3/pruned_tests/ = generated tests minus Stage 2 (L2)
             duplicates minus Stage 3 prunable tests.
5. Verify    (default on) every module that lost tests in Stage 3 is run
             again from its pruned file against the same mutants; its set of
             killed mutants must equal the original suite's.

Outputs (stage3/)
-----------------
stage3_summary.md / .csv          per tool and per project
stage3_redundancy_report.json     every group with its decision, every module
                                  with mutants and mutation scores
mutation_cache/<tool>/<project>/  raw kill matrices (reused on re-run unless
                                  the test file, the target source or the
                                  settings change; --fresh ignores them)
pruned_tests/                     final suite

Usage
-----
    python stage3/mutation_prune.py                      # everything
    python stage3/mutation_prune.py --tool claude        # one tool
    python stage3/mutation_prune.py --project 01_university_management
    python stage3/mutation_prune.py --max-mutants 30 --workers 8
    python stage3/mutation_prune.py --no-verify --no-write
"""
from __future__ import annotations

import argparse
import ast
import copy
import csv
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import time
import warnings
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)

ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = ROOT / "generated_tests"
STAGE2_DIR = ROOT / "stage2"
OUT_DIR = ROOT / "stage3"
DATASET = ROOT / "stage1" / "dataset.json"
BACKEND_MAIN = ROOT / "backend" / "main.py"
PROJECTS_DIR = ROOT / "research_projects"
LIB_VENV_PY = ROOT / "backend" / ".venv-libs" / "bin" / "python"

sys.path.insert(0, str(STAGE2_DIR))
import ast_prune  # noqa: E402  (Stage 2: test-case ids, module plans, pruning)

MUTATOR_VERSION = "2"   # bump when operators change, to invalidate the cache


# --------------------------------------------------------------------------- #
# Project configuration (shared with the backend, read without importing it)
# --------------------------------------------------------------------------- #
def load_projects() -> dict:
    """PROJECTS dict literal from backend/main.py (importing it starts the app)."""
    tree = ast.parse(BACKEND_MAIN.read_text())
    for node in tree.body:
        target = node.target if isinstance(node, ast.AnnAssign) else (
            node.targets[0] if isinstance(node, ast.Assign) and len(node.targets) == 1 else None)
        if isinstance(target, ast.Name) and target.id == "PROJECTS":
            return ast.literal_eval(node.value)
    raise RuntimeError("PROJECTS not found in backend/main.py")


def python_paths(project: str, meta: dict) -> list[str]:
    """Same sys.path as Stage 1's test runner (backend/stage1.py run_tests)."""
    paths = [str((PROJECTS_DIR / project / meta.get("src", "")).resolve())]
    paths += [str((PROJECTS_DIR / x).resolve()) for x in meta.get("extra_paths", [])]
    return paths


# --------------------------------------------------------------------------- #
# Mutation operators
# --------------------------------------------------------------------------- #
AOR = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Div, ast.Div: ast.Mult,
       ast.FloorDiv: ast.Div, ast.Mod: ast.Mult, ast.Pow: ast.Mult,
       ast.BitAnd: ast.BitOr, ast.BitOr: ast.BitAnd}
ORDERING = (ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Eq, ast.NotEq)
ROR = {**{op: [o for o in ORDERING if o is not op] for op in ORDERING},   # full ROR: 5 each
       ast.In: [ast.NotIn], ast.NotIn: [ast.In], ast.Is: [ast.IsNot], ast.IsNot: [ast.Is]}
LCR = {ast.And: ast.Or, ast.Or: ast.And}
OPERATORS = {
    "AOR": "arithmetic operator replacement (+ <-> -, * <-> /, // -> /, % -> *, ** -> *, & <-> |)",
    "ASR": "augmented assignment replacement (+= -> -=, ...), same table as AOR",
    "ROR": "relational operator replacement: each of < <= > >= == != by each of the other five; "
           "in <-> not in, is <-> is not",
    "LCR": "logical connector replacement (and <-> or)",
    "UOD": "unary operator deletion (not x -> x, -x -> x)",
    "COI": "condition negation (if c -> if not c, while, ternary)",
    "CRP": "constant replacement: n -> n+1 and n -> n-1, True <-> False, 's' -> 'XXsXX' "
           "(also in default argument values)",
    "RVR": "return value replacement (return x -> return None)",
    "BCR": "break <-> continue",
}
SKIP_FIELDS = {"decorator_list", "annotation", "returns", "type_comment", "type_params"}


def _sites(fn: ast.AST):
    """
    Every mutant of fn, in a fixed order, as (operator, node, parent, field, index, variant).
    Covers the body and default argument values; skips decorators, annotations,
    docstrings and the literal text of f-strings.
    """
    out = []

    def add(op, node, parent, fld, idx, variants):
        out.extend((op, node, parent, fld, idx, v) for v in variants)

    def visit(node, parent, fld, idx):
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) \
                and isinstance(node.value.value, str):
            return  # docstring / bare string statement
        if isinstance(node, ast.BinOp) and type(node.op) in AOR:
            add("AOR", node, parent, fld, idx, [AOR[type(node.op)]])
        elif isinstance(node, ast.AugAssign) and type(node.op) in AOR:
            add("ASR", node, parent, fld, idx, [AOR[type(node.op)]])
        elif isinstance(node, ast.Compare):
            for k, op in enumerate(node.ops):
                add("ROR", node, parent, fld, idx, [(k, new) for new in ROR.get(type(op), [])])
        elif isinstance(node, ast.BoolOp):
            add("LCR", node, parent, fld, idx, [LCR[type(node.op)]])
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.Not, ast.USub)):
            add("UOD", node, parent, fld, idx, [None])
        elif isinstance(node, ast.Constant) and not isinstance(parent, ast.JoinedStr):
            v = node.value
            if isinstance(v, bool):
                add("CRP", node, parent, fld, idx, [not v])
            elif isinstance(v, (int, float)):
                add("CRP", node, parent, fld, idx, [v + 1, v - 1])
            elif isinstance(v, str):
                add("CRP", node, parent, fld, idx, [f"XX{v}XX"])
        elif isinstance(node, ast.Return) and node.value is not None and not (
                isinstance(node.value, ast.Constant) and node.value.value is None):
            add("RVR", node, parent, fld, idx, [None])
        elif isinstance(node, (ast.Break, ast.Continue)):
            add("BCR", node, parent, fld, idx, [None])
        if isinstance(node, (ast.If, ast.While, ast.IfExp)) and not (
                isinstance(node.test, ast.UnaryOp) and isinstance(node.test.op, ast.Not)):
            add("COI", node, parent, fld, idx, [None])
        for name, value in ast.iter_fields(node):
            if name in SKIP_FIELDS:
                continue
            if isinstance(value, list):
                for i, child in enumerate(value):
                    if isinstance(child, ast.AST):
                        visit(child, node, name, i)
            elif isinstance(value, ast.AST):
                visit(value, node, name, None)

    for fld in ("defaults", "kw_defaults"):
        for i, d in enumerate(getattr(fn.args, fld)):
            if d is not None:
                visit(d, fn.args, fld, i)
    for i, st in enumerate(fn.body):
        if i == 0 and isinstance(st, ast.Expr) and isinstance(st.value, ast.Constant):
            continue
        visit(st, fn, "body", i)
    return out


def _replace(parent, fld, idx, new):
    if idx is None:
        setattr(parent, fld, new)
    else:
        getattr(parent, fld)[idx] = new


def _apply(site) -> str:
    """Mutate the site in place; return a description."""
    op, node, parent, fld, idx, variant = site
    if op in ("AOR", "ASR", "LCR"):
        old = type(node.op).__name__
        node.op = variant()
        return f"{old} -> {variant.__name__}"
    if op == "ROR":
        k, new = variant
        old = type(node.ops[k]).__name__
        node.ops[k] = new()
        return f"{old} -> {new.__name__}"
    if op == "UOD":
        _replace(parent, fld, idx, node.operand)
        return f"remove {type(node.op).__name__}"
    if op == "COI":
        node.test = ast.UnaryOp(op=ast.Not(), operand=node.test)
        return f"negate {type(node).__name__} condition"
    if op == "CRP":
        old = node.value
        node.value = variant
        return f"{old!r} -> {variant!r}"[:80]
    if op == "RVR":
        node.value = ast.Constant(None)
        return "return None"
    if op == "BCR":
        new = ast.Continue() if isinstance(node, ast.Break) else ast.Break()
        _replace(parent, fld, idx, new)
        return f"{type(node).__name__} -> {type(new).__name__}"
    raise ValueError(op)


def find_target(tree: ast.Module, name: str):
    """Last module-level def of `name` (looking into if/try blocks), skipping @overload stubs."""
    found = []

    def scan(body):
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name:
                decos = [ast.unparse(d) for d in node.decorator_list]
                if not any(d.split(".")[-1] == "overload" for d in decos):
                    found.append(node)
            elif isinstance(node, ast.If):
                scan(node.body)
                scan(node.orelse)
            elif isinstance(node, ast.Try):
                scan(node.body)
                for h in node.handlers:
                    scan(h.body)
                scan(node.orelse)
                scan(node.finalbody)
    scan(tree.body)
    return found[-1] if found else None


def make_mutants(source: str, func_name: str, max_mutants: int, seed_key: str) -> list[dict]:
    """
    All first-order mutants of func_name in source, as complete module sources.
    Returns [] if the function cannot be found.
    """
    tree = ast.parse(source)
    fn = find_target(tree, func_name)
    if fn is None:
        return []
    lines = source.splitlines(keepends=True)
    indent = " " * fn.col_offset

    def splice(new_fn) -> str:
        new_fn = copy.copy(new_fn)
        new_fn.decorator_list = []      # decorators stay in the original lines above
        text = ast.unparse(new_fn)
        text = "".join(indent + ln if ln.strip() else ln for ln in text.splitlines(keepends=True))
        return "".join(lines[:fn.lineno - 1]) + text + "\n" + "".join(lines[fn.end_lineno:])

    baseline_text = ast.unparse(fn)
    n_sites = len(_sites(fn))
    order = list(range(n_sites))
    if n_sites > max_mutants:
        rng = random.Random(int(hashlib.sha1(seed_key.encode()).hexdigest()[:8], 16))
        order = sorted(rng.sample(order, max_mutants))
    mutants, seen = [], {baseline_text}
    for k in order:
        work = copy.deepcopy(fn)
        site = _sites(work)[k]
        desc = _apply(site)
        text = ast.unparse(work)
        if text in seen:
            continue
        seen.add(text)
        new_src = splice(work)
        try:
            compile(new_src, "<mutant>", "exec", dont_inherit=True)
        except SyntaxError:
            continue
        line = getattr(site[1], "lineno", fn.lineno)
        mutants.append({"id": f"m{k:03d}", "op": site[0], "line": line, "desc": desc, "source": new_src})
    return mutants


# --------------------------------------------------------------------------- #
# pytest plugin: load the mutant through an import hook, record per-test outcomes
# --------------------------------------------------------------------------- #
PLUGIN = r'''
import importlib.machinery, json, os, sys

TARGET = os.environ.get("STAGE3_TARGET_MODULE") or None
TARGET_FILE = os.environ.get("STAGE3_TARGET_FILE")
MUTANT = os.environ.get("STAGE3_MUTANT_FILE") or None
OUT = os.environ["STAGE3_RESULTS"]
_state = {"loaded": False, "preloaded": bool(TARGET and TARGET in sys.modules)}


class _MutantLoader(importlib.machinery.SourceFileLoader):
    def get_code(self, fullname):
        with open(MUTANT, encoding="utf-8") as fh:
            src = fh.read()
        _state["loaded"] = True
        return compile(src, self.path, "exec", dont_inherit=True)


class _MutantFinder:
    def find_spec(self, fullname, path=None, target=None):
        if fullname != TARGET:
            return None
        spec = importlib.machinery.PathFinder.find_spec(fullname, path)
        if spec is None or not spec.origin or \
                os.path.realpath(spec.origin) != os.path.realpath(TARGET_FILE):
            return spec
        spec.loader = _MutantLoader(fullname, spec.origin)
        spec.cached = None
        return spec


if MUTANT and TARGET:
    sys.meta_path.insert(0, _MutantFinder())

_ids, _res, _collect_errors = {}, {}, []


def pytest_collection_modifyitems(session, config, items):
    seen = {}
    for it in items:
        cls = getattr(it, "cls", None)
        name = getattr(it, "originalname", None) or it.name.split("[")[0]
        func = f"{cls.__name__}::{name}" if cls else name
        if hasattr(it, "callspec"):
            k = seen.get(func, 0)
            seen[func] = k + 1
            _ids[it.nodeid] = f"{func}[{k}]"
        else:
            _ids[it.nodeid] = func


def pytest_collectreport(report):
    if report.failed:
        _collect_errors.append(report.nodeid or "<module>")


def pytest_runtest_logreport(report):
    tid = _ids.get(report.nodeid, report.nodeid)
    if report.failed:
        _res[tid] = "failed"
    elif report.skipped and tid not in _res:
        _res[tid] = "skipped"
    elif report.when == "call" and report.passed and tid not in _res:
        _res[tid] = "passed"


def pytest_sessionfinish(session, exitstatus):
    with open(OUT, "w") as fh:
        json.dump({"results": _res, "collect_errors": _collect_errors,
                   "mutant_loaded": _state["loaded"], "preloaded": _state["preloaded"]}, fh)
'''


class Runner:
    """Runs one test file under pytest, optionally with one mutated module."""

    def __init__(self, python: str, per_test_timeout: int):
        self.python = python
        self.per_test_timeout = per_test_timeout

    def run(self, test_file: Path, project: str, meta: dict, target_module: str,
            target_file: Path, mutant_src: str | None, n_tests: int) -> dict:
        with tempfile.TemporaryDirectory(prefix="stage3_") as tmp:
            tmp = Path(tmp)
            (tmp / "pytest.ini").write_text("[pytest]\n")
            (tmp / "stage3_plugin.py").write_text(PLUGIN)
            test_copy = tmp / test_file.name
            shutil.copy2(test_file, test_copy)
            stubs = tmp / "stubs"
            stubs.mkdir()
            for mod_name, attrs in meta.get("stub_modules", {}).items():
                (stubs / f"{mod_name}.py").write_text("".join(f"{k} = {v!r}\n" for k, v in attrs.items()))
            env = {**os.environ,
                   "PYTHONPATH": os.pathsep.join(python_paths(project, meta) + [str(stubs), str(tmp)]),
                   "PYTHONDONTWRITEBYTECODE": "1",
                   "STAGE3_RESULTS": str(tmp / "results.json"),
                   "STAGE3_TARGET_MODULE": target_module,
                   "STAGE3_TARGET_FILE": str(target_file)}
            if mutant_src is not None:
                (tmp / "mutant_src.py.txt").write_text(mutant_src)
                env["STAGE3_MUTANT_FILE"] = str(tmp / "mutant_src.py.txt")
            cmd = [self.python, "-m", "pytest", str(test_copy), "-q", "-p", "no:cacheprovider",
                   "-p", "stage3_plugin", "-c", str(tmp / "pytest.ini"), "--rootdir", str(tmp),
                   "--timeout", str(self.per_test_timeout)]
            try:
                proc = subprocess.run(cmd, cwd=tmp, env=env, capture_output=True, text=True,
                                      timeout=60 + (self.per_test_timeout + 1) * max(n_tests, 1))
            except subprocess.TimeoutExpired:
                return {"status": "timeout"}
            res_file = tmp / "results.json"
            if not res_file.exists():
                return {"status": "crashed", "output": (proc.stdout + proc.stderr)[-1500:]}
            data = json.loads(res_file.read_text())
            data["status"] = "ok"
            if data["collect_errors"] and not data["results"]:
                data["status"] = "collect_error"
            if mutant_src is not None and not data["mutant_loaded"]:
                data["status"] = "not_loaded"
            return data


# --------------------------------------------------------------------------- #
# Kill matrix for one module (cached)
# --------------------------------------------------------------------------- #
def _sha(*parts: str) -> str:
    h = hashlib.sha1()
    for p in parts:
        h.update(p.encode())
        h.update(b"\0")
    return h.hexdigest()


def kill_matrix(job: dict, runner: Runner, settings: dict, fresh: bool) -> dict:
    """
    job: module, tool, project, target info. Returns
    {baseline: {test: outcome}, mutants: [{id, op, line, desc, status, killed_by: [tests]}], ...}
    """
    test_file = TESTS_DIR / job["module"]
    target_file = job["target_file"]
    test_src = test_file.read_text()
    target_src = target_file.read_text()
    key = _sha(MUTATOR_VERSION, json.dumps(settings, sort_keys=True), test_src, target_src,
               job["target_module"], job["function"])
    cache = OUT_DIR / "mutation_cache" / Path(job["module"]).with_suffix(".json")
    if not fresh and cache.exists():
        cached = json.loads(cache.read_text())
        if cached.get("key") == key:
            return cached

    n_tests = job["n_tests"]
    meta = job["meta"]
    base = runner.run(test_file, job["project"], meta, job["target_module"], target_file, None, n_tests)
    out = {"key": key, "module": job["module"], "target": job["target"],
           "target_file": str(target_file.relative_to(ROOT)), "function": job["function"],
           "baseline_status": base["status"], "baseline": base.get("results", {}),
           "baseline_collect_errors": base.get("collect_errors", []), "mutants": []}
    if base["status"] != "ok":
        out["error"] = base.get("output", base["status"])
    else:
        passing = [t for t, o in out["baseline"].items() if o == "passed"]
        mutants = make_mutants(target_src, job["function"], settings["max_mutants"], job["target"])
        out["mutants_generated"] = len(mutants)
        for m in mutants:
            r = runner.run(test_file, job["project"], meta, job["target_module"], target_file,
                           m["source"], n_tests)
            st = r["status"]
            if st in ("timeout", "collect_error", "crashed"):
                killed = list(passing)          # the suite as a whole detects it
            elif st == "ok":
                res = r["results"]
                killed = [t for t in passing if res.get(t, "failed") != "passed"]
            else:                               # not_loaded: the mutant never ran
                killed = []
            out["mutants"].append({k: m[k] for k in ("id", "op", "line", "desc")}
                                  | {"status": st, "killed_by": killed})
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(out, indent=1))
    return out


# --------------------------------------------------------------------------- #
# Group decision
# --------------------------------------------------------------------------- #
VALID = ("ok", "timeout", "collect_error", "crashed")


def decide_group(group: dict, matrix: dict) -> dict:
    module = group["module"]
    members = [m for m in group["members"] if m["status"] == "unique"]   # still in Stage 2 suite
    valid = [m for m in matrix.get("mutants", []) if m["status"] in VALID]
    kills = defaultdict(set)
    for mu in valid:
        for t in mu["killed_by"]:
            kills[t].add(mu["id"])

    def local(tid):  # Stage 2 id "module::func[case]" -> plugin id "func[case]"
        return tid.split("::", 1)[1]

    baseline = matrix.get("baseline", {})
    rows = []
    for m in members:
        lid = local(m["id"])
        outcome = baseline.get(lid, "missing")
        rows.append({"id": m["id"], "line": m["line"], "baseline": outcome,
                     "kills": sorted(kills.get(lid, ())), "decision": "keep", "reason": None})
    eligible = [r for r in rows if r["baseline"] == "passed"]
    for r in rows:
        if r["baseline"] != "passed":
            r["reason"] = f"not judged: {r['baseline']} on original code"

    union = set().union(*(set(r["kills"]) for r in eligible)) if eligible else set()
    res = {"group_id": group["group_id"], "module": module, "tool": group["tool"],
           "project": group["project"], "target": group["target"], "size": group["size"],
           "members_in_stage2_suite": len(members), "eligible": len(eligible),
           "mutants_valid": len(valid), "group_kills": len(union), "members": rows}

    if matrix.get("baseline_status") != "ok":
        res["verdict"] = "inconclusive_module_did_not_run"
    elif not valid:
        res["verdict"] = "inconclusive_no_mutants"
    elif len(eligible) < 2:
        res["verdict"] = "inconclusive_too_few_passing"
    elif not union:
        res["verdict"] = "inconclusive_no_kills"
        for r in eligible:
            r["reason"] = "no member kills any mutant: no evidence, kept"
    else:
        covered, keep = set(), []
        pool = list(eligible)
        while covered != union:
            best = max(pool, key=lambda r: (len(set(r["kills"]) - covered), len(r["kills"]), -pool.index(r)))
            keep.append(best)
            pool.remove(best)
            covered |= set(best["kills"])
        keep_ids = {r["id"] for r in keep}
        for r in eligible:
            if r["id"] in keep_ids:
                r["reason"] = "needed to keep the group's killed mutants"
            else:
                r["decision"] = "prune"
                # someone kept who kills a superset, if any; otherwise the kept set as a whole
                sup = next((k["id"] for k in keep if set(r["kills"]) <= set(k["kills"])), None)
                r["reason"] = (f"kills subsumed by {sup}" if sup else "kills subsumed by kept members")
                r["subsumed_by"] = sup or sorted(keep_ids)
        n_prune = len(eligible) - len(keep)
        res["verdict"] = "all_needed" if n_prune == 0 else (
            "collapse_to_one" if len(keep) == 1 and len(rows) == len(eligible) else "partially_prunable")
        res["identical_kill_sets"] = len({tuple(r["kills"]) for r in eligible}) == 1
    res["pruned"] = sum(r["decision"] == "prune" for r in rows)
    return res


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #
def pct(a, b):
    return round(100 * a / b, 2) if b else 0.0


def suite_kills(matrix: dict, tests: set[str]) -> set[str]:
    return {mu["id"] for mu in matrix.get("mutants", []) if mu["status"] in VALID
            and any(t in tests for t in mu["killed_by"])}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tool", action="append", help="only this tool (repeatable)")
    ap.add_argument("--project", action="append", help="only this project (repeatable)")
    ap.add_argument("--max-mutants", type=int, default=200, help="per function under test (default 200; the largest target has 170, so none is sampled)")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    ap.add_argument("--timeout", type=int, default=5, help="per-test timeout in seconds (default 5)")
    ap.add_argument("--fresh", action="store_true", help="ignore cached kill matrices")
    ap.add_argument("--no-verify", action="store_true", help="skip re-running the pruned modules")
    ap.add_argument("--no-write", action="store_true", help="do not write pruned_tests/")
    ap.add_argument("--from-cache", action="store_true",
                    help="build the report from mutation_cache/ only: run no tests, skip verification")
    ap.add_argument("--python", default=os.environ.get("LIBRARY_PYTHON") or
                    (str(LIB_VENV_PY) if LIB_VENV_PY.exists() else sys.executable))
    args = ap.parse_args()

    groups_file = STAGE2_DIR / "stage2_l3_groups.json"
    if not groups_file.exists():
        sys.exit("stage2/stage2_l3_groups.json not found: run stage2/ast_prune.py first")
    groups = json.loads(groups_file.read_text())["groups"]
    stage2 = json.loads((STAGE2_DIR / "stage2_redundancy_report.json").read_text())
    if args.tool:
        groups = [g for g in groups if g["tool"] in args.tool]
        stage2["tests"] = [t for t in stage2["tests"] if t["tool"] in args.tool]
    if args.project:
        groups = [g for g in groups if g["project"] in args.project]
        stage2["tests"] = [t for t in stage2["tests"] if t["project"] in args.project]

    projects = load_projects()
    dataset = {f["id"]: f for f in json.loads(DATASET.read_text())["functions"]}
    settings = {"max_mutants": args.max_mutants, "timeout": args.timeout}
    runner = Runner(args.python, args.timeout)

    # tests per module (Stage 2 ids), to size timeouts and compute suites
    tests_by_module = defaultdict(list)
    for t in stage2["tests"]:
        tests_by_module[t["id"].split("::", 1)[0]].append(t)

    jobs, skipped = {}, []
    for g in groups:
        if g["module"] in jobs:
            continue
        f = dataset.get(g["target"])
        if f is None:
            skipped.append({"module": g["module"], "reason": "target not in stage1/dataset.json"})
            continue
        meta = projects[g["project"]]
        jobs[g["module"]] = {
            "module": g["module"], "tool": g["tool"], "project": g["project"], "target": g["target"],
            "function": f["function"], "target_module": f["module"], "meta": meta,
            "target_file": (PROJECTS_DIR / g["project"] / meta.get("src", "") / f["file"]).resolve(),
            "n_tests": len(tests_by_module[g["module"]]),
        }

    print(f"Stage 3: {len(groups):,} L3 groups in {len(jobs):,} modules; "
          f"up to {args.max_mutants} mutants per function; {args.workers} workers; python {args.python}",
          file=sys.stderr)
    t0 = time.time()
    matrices = {}
    if args.from_cache:
        for m in list(jobs):
            cache = OUT_DIR / "mutation_cache" / Path(m).with_suffix(".json")
            if cache.exists():
                matrices[m] = json.loads(cache.read_text())
            else:
                skipped.append({"module": m, "reason": "no kill matrix in mutation_cache/"})
                del jobs[m]
        print(f"  loaded {len(matrices):,} kill matrices from mutation_cache/", file=sys.stderr)
    else:
        with ThreadPoolExecutor(args.workers) as pool:
            futs = {pool.submit(kill_matrix, j, runner, settings, args.fresh): m for m, j in jobs.items()}
            for i, fut in enumerate(as_completed(futs), 1):
                matrices[futs[fut]] = fut.result()
                if i % 50 == 0 or i == len(futs):
                    print(f"  {i}/{len(futs)} modules  ({time.time() - t0:.0f}s)", file=sys.stderr)

    # ---- decisions -------------------------------------------------------- #
    decisions = [decide_group(g, matrices[g["module"]]) for g in groups if g["module"] in matrices]
    remove = defaultdict(dict)   # module -> {test id: reason}
    for d in decisions:
        for r in d["members"]:
            if r["decision"] == "prune":
                remove[d["module"]][r["id"]] = f"stage3:{d['group_id']}"

    # ---- write the pruned suite ------------------------------------------- #
    pruned_dir = OUT_DIR / "pruned_tests"
    not_cut = set()
    if not args.no_write:
        if pruned_dir.exists() and not args.tool and not args.project:
            shutil.rmtree(pruned_dir)
        for f in sorted(TESTS_DIR.glob("*/*/*.py")):
            tool, project = f.parts[-3], f.parts[-2]
            if (args.tool and tool not in args.tool) or (args.project and project not in args.project):
                continue
            rel = str(f.relative_to(TESTS_DIR))
            cases, _, pruned = ast_prune.analyze_module(f, tool, project, remove.get(rel))
            not_cut |= {tc.id for tc in cases if tc.id in remove.get(rel, {}) and not tc.prunable}
            dst = pruned_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(pruned)
            ast.parse(pruned)

    # ---- module mutation scores (from the matrix) ------------------------- #
    stage2_kept = {m: {t["id"].split("::", 1)[1] for t in ts if t["status"] == "unique"}
                   for m, ts in tests_by_module.items()}
    modules = []
    for m, mx in sorted(matrices.items()):
        valid = [mu for mu in mx.get("mutants", []) if mu["status"] in VALID]
        passing = {t for t, o in mx.get("baseline", {}).items() if o == "passed"}
        # pytest ids "func[k]" of a parametrize Stage 2 could not expand belong to its
        # single Stage 2 test "func" (opaque: never grouped, never removed)
        s2 = {t for t in passing
              if t in stage2_kept[m] or (t.endswith("]") and t.rsplit("[", 1)[0] in stage2_kept[m])}
        s3 = s2 - {t.split("::", 1)[1] for t in remove.get(m, {}) if t not in not_cut}
        k_all, k2, k3 = suite_kills(mx, passing), suite_kills(mx, s2), suite_kills(mx, s3)
        modules.append({
            "module": m, "tool": jobs[m]["tool"], "project": jobs[m]["project"], "target": jobs[m]["target"],
            "baseline_status": mx["baseline_status"], "tests_passing": len(passing),
            "mutants_generated": mx.get("mutants_generated", 0), "mutants_valid": len(valid),
            "mutants_not_loaded": sum(mu["status"] == "not_loaded" for mu in mx.get("mutants", [])),
            "killed_original": len(k_all), "killed_stage2": len(k2), "killed_stage3": len(k3),
            "score_original": pct(len(k_all), len(valid)), "score_stage3": pct(len(k3), len(valid)),
            "tests_removed_stage3": len(s2 - s3), "_predicted": sorted(k3),
        })

    # ---- verification: re-run pruned files -------------------------------- #
    verify = {"ran": False}
    if not args.no_verify and not args.no_write and not args.from_cache:
        todo = [mod for mod in modules if mod["tests_removed_stage3"] and mod["baseline_status"] == "ok"]
        print(f"Verifying {len(todo):,} pruned modules against their mutants...", file=sys.stderr)

        def check(mod):
            job, mx = jobs[mod["module"]], matrices[mod["module"]]
            pf = pruned_dir / mod["module"]
            target_src = job["target_file"].read_text()
            by_id = {m["id"]: m for m in make_mutants(target_src, job["function"],
                                                       args.max_mutants, job["target"])}
            base = runner.run(pf, job["project"], job["meta"], job["target_module"], job["target_file"],
                              None, job["n_tests"])
            passing = {t for t, o in base.get("results", {}).items() if o == "passed"}
            killed = set()
            for mu in mx["mutants"]:
                if mu["status"] not in VALID:
                    continue
                r = runner.run(pf, job["project"], job["meta"], job["target_module"], job["target_file"],
                               by_id[mu["id"]]["source"], job["n_tests"])
                if r["status"] in ("timeout", "collect_error", "crashed") or (
                        r["status"] == "ok" and any(r["results"].get(t, "failed") != "passed" for t in passing)):
                    killed.add(mu["id"])
            return mod, killed, base["status"]

        mismatches = []
        with ThreadPoolExecutor(args.workers) as pool:
            for fut in as_completed([pool.submit(check, mod) for mod in todo]):
                mod, killed, st = fut.result()
                ok = st == "ok" and killed == set(mod["_predicted"]) and len(killed) == mod["killed_original"]
                mod["verified"] = ok
                if not ok:
                    mismatches.append({"module": mod["module"], "baseline": st,
                                       "expected": mod["killed_original"], "got": len(killed),
                                       "lost": sorted(set(mod["_predicted"]) - killed),
                                       "gained": sorted(killed - set(mod["_predicted"]))})
        verify = {"ran": True, "modules": len(todo), "matching": len(todo) - len(mismatches),
                  "mismatches": mismatches}
    for mod in modules:
        mod.pop("_predicted")

    # ---- aggregate -------------------------------------------------------- #
    verdicts = Counter(d["verdict"] for d in decisions)

    def agg(sel_tool=None, sel_project=None):
        ds = [d for d in decisions if (not sel_tool or d["tool"] == sel_tool)
              and (not sel_project or d["project"] == sel_project)]
        ms = [m for m in modules if (not sel_tool or m["tool"] == sel_tool)
              and (not sel_project or m["project"] == sel_project)]
        s2 = [t for t in stage2["tests"] if (not sel_tool or t["tool"] == sel_tool)
              and (not sel_project or t["project"] == sel_project)]
        n_tests = len(s2)
        n_s2 = sum(t["status"] == "redundant" for t in s2)
        n_s3 = sum(r["decision"] == "prune" and r["id"] not in not_cut for d in ds for r in d["members"])
        v = Counter(d["verdict"] for d in ds)
        valid = sum(m["mutants_valid"] for m in ms)
        killed = sum(m["killed_original"] for m in ms)
        return {
            "tool": sel_tool or "ALL", "project": sel_project or "ALL",
            "tests": n_tests, "l3_groups": len(ds),
            "group_tests_judged": sum(d["eligible"] for d in ds),
            "all_needed": v["all_needed"], "partially_prunable": v["partially_prunable"],
            "collapse_to_one": v["collapse_to_one"],
            "inconclusive": sum(n for k, n in v.items() if k.startswith("inconclusive")),
            "removed_stage2": n_s2, "removed_stage3": n_s3,
            "kept": n_tests - n_s2 - n_s3,
            "reduction_stage2_pct": pct(n_s2, n_tests), "reduction_total_pct": pct(n_s2 + n_s3, n_tests),
            "modules": len(ms), "mutants_valid": valid,
            "mutants_killed": killed, "mutants_survived": valid - killed,
            "score_original_pct": pct(killed, valid),
            "score_after_pct": pct(sum(m["killed_stage3"] for m in ms), valid),
        }

    tools = sorted({d["tool"] for d in decisions})
    tool_rows = [agg(t) for t in tools]
    total_row = agg()
    project_rows = [agg(t, p) for t in tools for p in sorted({d["project"] for d in decisions if d["tool"] == t})]

    OUT_DIR.mkdir(exist_ok=True)
    with open(OUT_DIR / "stage3_summary.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(total_row))
        w.writeheader()
        w.writerows(project_rows + tool_rows + [total_row])

    op_counts = Counter()
    for mx in matrices.values():
        for mu in mx.get("mutants", []):
            if mu["status"] in VALID:
                op_counts[mu["op"]] += 1
    report = {
        "method": "first-order AST mutation of the function under test; per L3 group, greedy minimal "
                  "subset of passing members that keeps every mutant the group kills",
        "settings": settings | {"mutator_version": MUTATOR_VERSION, "python": args.python,
                                "operators": OPERATORS},
        "runtime_seconds": round(time.time() - t0), "from_cache": args.from_cache,
        "totals": total_row, "per_tool": tool_rows, "per_project": project_rows,
        "verdicts": dict(verdicts), "mutants_by_operator": dict(op_counts),
        "tests_prunable_but_not_cut": sorted(not_cut),
        "verification": verify, "skipped_modules": skipped,
        "modules": modules, "groups": decisions,
    }
    (OUT_DIR / "stage3_redundancy_report.json").write_text(json.dumps(report, indent=1))

    # ---- markdown --------------------------------------------------------- #
    md = ["# Stage 3 — Mutation validation of structure-only (L3) near-duplicates", "",
          f"Mutants: first-order AST mutants of the function under test, at most {args.max_mutants} "
          f"per function. A group member is pruned only if every mutant it kills is also killed by "
          f"the members that are kept.", "",
          "| Tool | Tests | L3 groups | All needed | Partly prunable | Collapse to one | Inconclusive | "
          "Removed S2 | Removed S3 | Kept | Total reduction | Mutation score before → after |",
          "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for r in tool_rows + [total_row]:
        md.append(f"| {r['tool']} | {r['tests']:,} | {r['l3_groups']:,} | {r['all_needed']:,} | "
                  f"{r['partially_prunable']:,} | {r['collapse_to_one']:,} | {r['inconclusive']:,} | "
                  f"{r['removed_stage2']:,} | {r['removed_stage3']:,} | {r['kept']:,} | "
                  f"{r['reduction_total_pct']}% | {r['score_original_pct']}% → {r['score_after_pct']}% |")
    md += ["", "## Verdicts", ""]
    md += [f"- {k}: {v:,}" for k, v in sorted(verdicts.items())]
    md += ["", "## Mutants by operator", "", "| Operator | Meaning | Mutants |", "|---|---|---:|"]
    md += [f"| {k} | {OPERATORS[k]} | {op_counts[k]:,} |" for k in OPERATORS]
    md += ["", "## Verification", ""]
    if verify["ran"]:
        md.append(f"Re-ran {verify['modules']:,} pruned modules against their mutants: "
                  f"{verify['matching']:,} kill exactly the same mutants as the original suite, "
                  f"{len(verify['mismatches'])} do not.")
        md += [f"- `{x['module']}`: expected {x['expected']}, got {x['got']} "
               f"(lost {x['lost']}, gained {x['gained']}, baseline {x['baseline']})"
               for x in verify["mismatches"][:50]]
    else:
        md.append("Not run (--no-verify or --no-write).")
    md += ["", "## Per project", "",
           "| Tool | Project | Groups | Removed S3 | Total reduction | Score before → after |",
           "|---|---|---:|---:|---:|---|"]
    for r in project_rows:
        md.append(f"| {r['tool']} | {r['project']} | {r['l3_groups']:,} | {r['removed_stage3']:,} | "
                  f"{r['reduction_total_pct']}% | {r['score_original_pct']}% → {r['score_after_pct']}% |")
    if skipped:
        md += ["", "## Skipped modules", ""] + [f"- `{s['module']}`: {s['reason']}" for s in skipped]
    (OUT_DIR / "stage3_summary.md").write_text("\n".join(md) + "\n")

    print("\n".join(md[4:4 + len(tool_rows) + 3]))
    print(f"\nVerdicts: {dict(verdicts)}")
    if verify["ran"]:
        print(f"Verification: {verify['matching']}/{verify['modules']} pruned modules kill the same mutants")
    print(f"Runtime {time.time() - t0:.0f}s. Outputs in stage3/: stage3_summary.md, stage3_summary.csv, "
          f"stage3_redundancy_report.json, mutation_cache/" + ("" if args.no_write else ", pruned_tests/"))


if __name__ == "__main__":
    main()
