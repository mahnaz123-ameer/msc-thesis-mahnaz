#!/usr/bin/env python3
"""
Stage 4 — coverage gap analysis of the pruned test suite.

Stage 3 left the final suite in stage3/pruned_tests/<tool>/<project>/. Stage 4
measures which lines and branches of the functions under test that suite never
executes.

Pipeline
--------
1. Run     Every pruned test module is run on its own with pytest + pytest-cov
           (branch coverage on), with the same sys.path as Stages 1 and 3. Each
           run measures the whole source tree of its project (the project
           folder, or the library's packages), so lines a test reaches
           indirectly count too. One coverage data file per module, cached in
           stage4/coverage_cache/ (reused unless the test file, the target
           source or the settings change; --fresh ignores the cache).
           Coverage counts lines that ran, whether the test passed or not; the
           outcome of every module is recorded next to it.
2. Combine Per tool and project, the module data files are merged: that is
           what the tool's whole suite covers. "any" merges all three tools.
3. Analyse For every function in stage1/dataset.json, its body (first statement
           after the docstring up to the end of the def; decorators, the def
           line and the docstring run at import time and are left out) is cut
           out of the file analysis:
             suite     lines / branches covered by any test of the tool's suite
             own       lines / branches covered by the function's own test
                       module (the file Stage 1 generated for it)
           A branch is a possible jump from a line with two or more exits
           (if/while/for/try/match, short-circuit is not split); coverage.py's
           arc analysis decides which jumps exist.
           Per file the same numbers are summed over its target functions; the
           whole file (module-level lines included) is reported for reference.

Outputs (stage4/)
-----------------
coverage_report.json   per tool: totals; per project -> per file -> per function:
                       statements, covered, missing lines, missing branches,
                       for the suite and for the function's own test module
stage4_summary.md      readable summary
coverage_cache/        raw coverage data per test module (not committed)

Usage
-----
    python stage4/coverage_gaps.py                     # everything
    python stage4/coverage_gaps.py --tool claude       # one tool
    python stage4/coverage_gaps.py --project flask
    python stage4/coverage_gaps.py --workers 8 --fresh
    python stage4/coverage_gaps.py --from-cache        # rebuild report, run nothing
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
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
OUT_DIR = ROOT / "stage4"
CACHE_DIR = OUT_DIR / "coverage_cache"
PRUNED_DIR = ROOT / "stage3" / "pruned_tests"
DATASET = ROOT / "stage1" / "dataset.json"
PROJECTS_DIR = ROOT / "research_projects"
TOOLS = ("chatgpt", "claude", "gemini")
ANY = "any"                       # union of the three tools' suites
VERSION = "2"                     # bump when the run setup changes, to invalidate the cache

sys.path.insert(0, str(ROOT / "stage3"))
sys.path.insert(0, str(ROOT / "stage2"))
import mutation_prune as s3       # noqa: E402  (projects, sys.path, find_target, library venv)
import ast_prune                  # noqa: E402  (test file stem -> function id)


# --------------------------------------------------------------------------- #
# Running one test module under pytest-cov
# --------------------------------------------------------------------------- #
PLUGIN = r'''
import json, os
_res = {}

def pytest_runtest_logreport(report):
    if report.failed:
        _res[report.nodeid] = "error" if report.when != "call" else "failed"
    elif report.skipped and report.nodeid not in _res:
        _res[report.nodeid] = "skipped"
    elif report.when == "call" and report.passed and report.nodeid not in _res:
        _res[report.nodeid] = "passed"

def pytest_collectreport(report):
    if report.failed:
        _res[report.nodeid or "<module>"] = "collect_error"
    elif report.skipped:
        _res[report.nodeid or "<module>"] = "skipped"

def pytest_sessionfinish(session, exitstatus):
    with open(os.environ["STAGE4_RESULTS"], "w") as fh:
        json.dump(_res, fh)
'''


def source_dirs(project: str, meta: dict) -> list[Path]:
    """What to measure: the domain project's folder, or the library's own packages."""
    base = (PROJECTS_DIR / project / meta.get("src", "")).resolve()
    if meta.get("kind") == "library":
        return [base / p for p in meta.get("packages", []) if (base / p).is_dir()]
    return [base]


def run_module(test_file: Path, project: str, meta: dict, data_file: Path,
               python: str, timeout: int) -> dict:
    n_defs = len(re.findall(r"^\s*(?:async\s+)?def test_", test_file.read_text(), re.M))
    with tempfile.TemporaryDirectory(prefix="stage4_") as tmp:
        tmp = Path(tmp)
        (tmp / "pytest.ini").write_text("[pytest]\n")
        (tmp / "stage4_plugin.py").write_text(PLUGIN)
        (tmp / ".coveragerc").write_text(f"[run]\nbranch = True\ndata_file = {data_file}\n")
        shutil.copy2(test_file, tmp / test_file.name)
        stubs = tmp / "stubs"
        stubs.mkdir()
        for mod_name, attrs in meta.get("stub_modules", {}).items():
            (stubs / f"{mod_name}.py").write_text("".join(f"{k} = {v!r}\n" for k, v in attrs.items()))
        env = {**os.environ,
               "PYTHONPATH": os.pathsep.join(s3.python_paths(project, meta) + [str(stubs), str(tmp)]),
               "PYTHONDONTWRITEBYTECODE": "1",
               "STAGE4_RESULTS": str(tmp / "results.json")}
        env.pop("COVERAGE_FILE", None)
        cmd = [python, "-m", "pytest", str(tmp / test_file.name), "-q", "-p", "no:cacheprovider",
               "-p", "stage4_plugin", "-c", str(tmp / "pytest.ini"), "--rootdir", str(tmp),
               "--timeout", str(timeout), "--cov-config", str(tmp / ".coveragerc"),
               "--cov-branch", "--cov-report="]
        cmd += [f"--cov={d}" for d in source_dirs(project, meta)]
        if data_file.exists():
            data_file.unlink()
        t0 = time.time()
        try:
            proc = subprocess.run(cmd, cwd=tmp, env=env, capture_output=True, text=True,
                                  timeout=90 + (timeout + 1) * max(n_defs, 1) * 4)
        except subprocess.TimeoutExpired:
            return {"status": "timeout", "outcomes": {}, "seconds": round(time.time() - t0, 2)}
        res = tmp / "results.json"
        outcomes = Counter(json.loads(res.read_text()).values()) if res.exists() else Counter()
        if outcomes.get("collect_error") and sum(outcomes.values()) == outcomes["collect_error"]:
            status = "collect_error"    # e.g. the test imports a name the source does not have
        elif not res.exists():
            status = "crashed"
        elif not data_file.exists():
            status = "no_data"
        elif not outcomes or set(outcomes) == {"skipped"}:
            status = "skipped"          # e.g. pytest.importorskip of a package that is not installed
        else:
            status = "ok"
        out = {"status": status, "outcomes": dict(outcomes), "seconds": round(time.time() - t0, 2)}
        if status != "ok":
            out["output"] = (proc.stdout + proc.stderr)[-1500:]
        return out


def _sha(*parts: str) -> str:
    h = hashlib.sha1()
    for p in parts:
        h.update(p.encode())
        h.update(b"\0")
    return h.hexdigest()


def cached_run(job: dict, python: str, timeout: int, fresh: bool) -> dict:
    base = CACHE_DIR / job["tool"] / job["project"] / job["test_file"].stem
    data_file, meta_file = base.with_suffix(".coverage"), base.with_suffix(".json")
    key = _sha(VERSION, str(timeout), job["test_file"].read_text(),
               job["target_file"].read_text() if job["target_file"] else "")
    if not fresh and meta_file.exists():
        meta = json.loads(meta_file.read_text())
        if meta.get("key") == key and (data_file.exists() or meta["status"] != "ok"):
            return meta | {"data_file": str(data_file), "cached": True}
    base.parent.mkdir(parents=True, exist_ok=True)
    r = run_module(job["test_file"], job["project"], job["meta"], data_file, python, timeout)
    meta = {"key": key, **r}
    meta_file.write_text(json.dumps(meta, indent=1))
    return meta | {"data_file": str(data_file), "cached": False}


# --------------------------------------------------------------------------- #
# Analysis
# --------------------------------------------------------------------------- #
def body_range(fn: ast.AST) -> tuple[int, int]:
    """Lines of the function body that run when it is called (docstring left out)."""
    body = fn.body
    if len(body) > 1 and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) \
            and isinstance(body[0].value.value, str):
        body = body[1:]
    return body[0].lineno, fn.end_lineno


def docstring_lines(fn: ast.AST):
    """[first, last] line of the function's docstring, or None."""
    b = fn.body[0]
    if isinstance(b, ast.Expr) and isinstance(b.value, ast.Constant) and isinstance(b.value.value, str):
        return [b.lineno, b.end_lineno]
    return None


class FileAnalyzer:
    """Static analysis of one source file (parsed once), applied to any coverage data."""

    def __init__(self, path: Path, cov):
        from coverage.python import PythonFileReporter
        self.fr = PythonFileReporter(str(path), coverage=cov)
        self.precision = cov.config.precision
        self.fr.parser  # parse now, once

    def analyze(self, data):
        from coverage.results import analysis_from_file_reporter
        return analysis_from_file_reporter(data, self.precision, self.fr, self.fr.filename)


def pct(a, b):
    return round(100 * a / b, 2) if b else None


def cut(analysis, lo: int, hi: int, with_lists: bool = True) -> dict:
    """Coverage numbers of lines lo..hi of an Analysis."""
    stmts = sorted(l for l in analysis.statements if lo <= l <= hi)
    missing = sorted(l for l in analysis.missing if lo <= l <= hi)
    exits = analysis.exit_counts
    branch_lines = [l for l in analysis._branch_lines() if lo <= l <= hi]
    n_br = sum(exits[l] for l in branch_lines)
    mba = analysis.missing_branch_arcs()
    miss_br = sorted((a, b) for a, bs in mba.items() if lo <= a <= hi for b in bs)
    partial = sorted({a for a, _ in miss_br if a not in analysis.missing})
    out = {"statements": len(stmts), "covered": len(stmts) - len(missing),
           "line_pct": pct(len(stmts) - len(missing), len(stmts)),
           "branches": n_br, "branches_covered": n_br - len(miss_br),
           "branch_pct": pct(n_br - len(miss_br), n_br)}
    if with_lists:
        out |= {"missing_lines": missing, "partial_lines": partial,
                "missing_branches": [list(x) for x in miss_br]}
    return out


def status_of(c: dict) -> str:
    if not c["statements"]:
        return "empty"
    if c["covered"] == 0:
        return "uncovered"
    if c["covered"] == c["statements"] and c["branches_covered"] == c["branches"]:
        return "full"
    return "partial"


def add_into(acc: dict, c: dict):
    for k in ("statements", "covered", "branches", "branches_covered"):
        acc[k] = acc.get(k, 0) + c[k]


def finish(acc: dict) -> dict:
    acc = {k: acc.get(k, 0) for k in ("statements", "covered", "branches", "branches_covered")} | acc
    acc["line_pct"] = pct(acc["covered"], acc["statements"])
    acc["branch_pct"] = pct(acc["branches_covered"], acc["branches"])
    acc["missing_lines"] = acc["statements"] - acc["covered"]
    acc["missing_branches"] = acc["branches"] - acc["branches_covered"]
    return acc


def summarize(fns: list[dict], tool: str) -> dict:
    """Totals over functions for one tool: suite and own-module coverage, status counts."""
    suite, own = {}, {}
    st = Counter()
    with_module = 0
    for f in fns:
        c = f["coverage"].get(tool)
        if not c:
            continue
        add_into(suite, c)
        st[c["status"]] += 1
        if c.get("own"):
            with_module += 1
            add_into(own, c["own"])
    s = finish(suite)
    o = finish(own)
    return s | {"functions": sum(st.values()), "functions_with_test_module": with_module,
                "full": st["full"], "partial": st["partial"], "uncovered": st["uncovered"],
                "empty": st["empty"],
                "own_line_pct": o["line_pct"], "own_branch_pct": o["branch_pct"]}


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tool", action="append", choices=TOOLS, help="only this tool (repeatable)")
    ap.add_argument("--project", action="append", help="only this project (repeatable)")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 4)
    ap.add_argument("--timeout", type=int, default=10, help="per-test timeout in seconds (default 10)")
    ap.add_argument("--fresh", action="store_true", help="ignore cached coverage data")
    ap.add_argument("--from-cache", action="store_true", help="build the report from coverage_cache/ only")
    ap.add_argument("--python", default=os.environ.get("LIBRARY_PYTHON") or
                    (str(s3.LIB_VENV_PY) if s3.LIB_VENV_PY.exists() else sys.executable))
    args = ap.parse_args()

    if not PRUNED_DIR.exists():
        sys.exit("stage3/pruned_tests/ not found: run stage3/mutation_prune.py first")
    projects = s3.load_projects()
    functions = json.loads(DATASET.read_text())["functions"]
    stem_to_id = ast_prune.target_ids()
    tools = args.tool or list(TOOLS)
    sel_projects = [p for p in projects if not args.project or p in args.project]
    functions = [f for f in functions if f["project"] in sel_projects]

    def target_path(f):
        return (PROJECTS_DIR / f["project"] / projects[f["project"]].get("src", "") / f["file"]).resolve()

    # ---- jobs ------------------------------------------------------------- #
    by_id = {f["id"]: f for f in functions}
    jobs = []
    for tool in tools:
        for project in sel_projects:
            for tf in sorted((PRUNED_DIR / tool / project).glob("test_*.py")):
                fid = stem_to_id.get(tf.stem)
                f = by_id.get(fid)
                jobs.append({"tool": tool, "project": project, "test_file": tf, "function_id": fid,
                             "target_file": target_path(f) if f else None, "meta": projects[project]})

    print(f"Stage 4: {len(jobs):,} pruned test modules, {len(functions):,} functions under test; "
          f"{args.workers} workers; python {args.python}", file=sys.stderr)
    t0 = time.time()
    runs = {}
    if args.from_cache:
        for j in jobs:
            base = CACHE_DIR / j["tool"] / j["project"] / j["test_file"].stem
            if base.with_suffix(".json").exists():
                runs[str(j["test_file"])] = json.loads(base.with_suffix(".json").read_text()) | {
                    "data_file": str(base.with_suffix(".coverage")), "cached": True}
    else:
        with ThreadPoolExecutor(args.workers) as pool:
            futs = {pool.submit(cached_run, j, args.python, args.timeout, args.fresh): j for j in jobs}
            for i, fut in enumerate(as_completed(futs), 1):
                runs[str(futs[fut]["test_file"])] = fut.result()
                if i % 100 == 0 or i == len(futs):
                    print(f"  {i}/{len(futs)} modules  ({time.time() - t0:.0f}s)", file=sys.stderr)
    run_seconds = time.time() - t0

    # ---- load coverage data ----------------------------------------------- #
    from coverage import Coverage
    from coverage.data import CoverageData

    cov = Coverage(branch=True, config_file=False)   # default exclusions: "# pragma: no cover"
    cov._init()

    def read_data(path):
        d = CoverageData(basename=path, no_disk=False)
        d.read()
        return d

    own_data = {}                                    # (tool, function id) -> CoverageData
    union = {}                                       # (tool, project) -> CoverageData
    module_rows = []
    for j in jobs:
        r = runs.get(str(j["test_file"]))
        row = {"tool": j["tool"], "project": j["project"],
               "module": str(j["test_file"].relative_to(PRUNED_DIR)), "function_id": j["function_id"],
               "status": r["status"] if r else "not_run", "outcomes": r.get("outcomes", {}) if r else {}}
        module_rows.append(row)
        if not r or not Path(r["data_file"]).exists():
            continue
        d = read_data(r["data_file"])
        if j["function_id"]:
            own_data[(j["tool"], j["function_id"])] = d
        for key in ((j["tool"], j["project"]), (ANY, j["project"])):
            if key not in union:
                union[key] = CoverageData(no_disk=True)
            union[key].update(d)
    all_tools = tools + [ANY]
    module_of = {(m["tool"], m["function_id"]): m for m in module_rows}

    # ---- analyse ---------------------------------------------------------- #
    analyzers, trees = {}, {}
    projects_out = []
    not_found = []
    for project in sel_projects:
        meta = projects[project]
        pf = [f for f in functions if f["project"] == project]
        files_out = []
        for file in sorted({f["file"] for f in pf}):
            path = target_path(next(f for f in pf if f["file"] == file))
            if not path.exists():
                not_found += [f["id"] for f in pf if f["file"] == file]
                continue
            fa = analyzers[path] = FileAnalyzer(path, cov)
            tree = trees[path] = ast.parse(path.read_text())
            suite_an = {t: fa.analyze(union[(t, project)]) if (t, project) in union else None for t in all_tools}
            fns_out = []
            for f in sorted((f for f in pf if f["file"] == file), key=lambda f: f["function"]):
                node = s3.find_target(tree, f["function"])
                if node is None:
                    not_found.append(f["id"])
                    continue
                lo, hi = body_range(node)
                static = suite_an[ANY] or fa.analyze(CoverageData(no_disk=True))
                entry = {"id": f["id"], "function": f["function"], "level": f.get("level"),
                         "complexity": f.get("complexity"), "def_line": node.lineno,
                         "start": lo, "end": hi,
                         "statement_lines": sorted(l for l in static.statements if lo <= l <= hi),
                         "docstring": docstring_lines(node),
                         "coverage": {}}
                for t in all_tools:
                    an = suite_an[t]
                    if an is None:                   # nothing of this tool ran for the project
                        c = cut(fa.analyze(CoverageData(no_disk=True)), lo, hi)
                    else:
                        c = cut(an, lo, hi)
                    c["status"] = status_of(c)
                    if t != ANY:
                        od = own_data.get((t, f["id"]))
                        if od is not None:
                            o = cut(fa.analyze(od), lo, hi)
                            o["status"] = status_of(o)
                            c["own"] = o
                        else:
                            c["own"] = None
                        mr = module_of.get((t, f["id"]))
                        c["test_module"] = {"status": mr["status"], "outcomes": mr["outcomes"]} if mr else None
                    entry["coverage"][t] = c
                fns_out.append(entry)
            whole = {t: (cut(suite_an[t], 1, 10 ** 9, with_lists=False) if suite_an[t] else None)
                     for t in all_tools}
            files_out.append({"file": file, "path": str(path.relative_to(ROOT)),
                              "summary": {t: summarize(fns_out, t) for t in all_tools},
                              "whole_file": whole, "functions": fns_out})
        all_fns = [fn for fl in files_out for fn in fl["functions"]]
        projects_out.append({"project": project, "name": meta.get("name", project), "kind": meta.get("kind"),
                             "summary": {t: summarize(all_fns, t) for t in all_tools}, "files": files_out})

    # ---- aggregate -------------------------------------------------------- #
    everything = [fn for p in projects_out for fl in p["files"] for fn in fl["functions"]]

    def run_stats(sel):
        ms = [m for m in module_rows if sel(m)]
        oc = Counter()
        for m in ms:
            oc.update(m["outcomes"])
        return {"modules": len(ms), "status": dict(Counter(m["status"] for m in ms)), "tests": dict(oc)}

    per_tool = []
    for t in all_tools:
        row = {"tool": t} | summarize(everything, t)
        row["runs"] = run_stats(lambda m, t=t: t == ANY or m["tool"] == t)
        per_tool.append(row)
    per_project = [{"tool": t, "project": p["project"], "kind": p["kind"]} | p["summary"][t]
                   for t in all_tools for p in projects_out]
    by_kind = [{"tool": t, "kind": k} | summarize([fn for p in projects_out if p["kind"] == k
                                                   for fl in p["files"] for fn in fl["functions"]], t)
               for t in all_tools for k in ("domain", "library")]

    report = {
        "method": "each pruned test module run alone under pytest-cov with branch coverage; module data "
                  "merged per tool and project ('any' = all three tools); every function under test cut "
                  "out of its file's analysis (body only: decorators, def line and docstring excluded)",
        "settings": {"timeout": args.timeout, "python": args.python, "version": VERSION,
                     "coverage_version": __import__("coverage").__version__,
                     "tools": tools, "projects": sel_projects},
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "runtime_seconds": round(time.time() - t0), "run_seconds": round(run_seconds),
        "from_cache": args.from_cache,
        "totals": next(r for r in per_tool if r["tool"] == ANY),
        "per_tool": per_tool, "per_kind": by_kind, "per_project": per_project,
        "functions_not_found": not_found,
        "modules_not_ok": [m for m in module_rows if m["status"] != "ok"],
        "projects": projects_out,
    }
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "coverage_report.json").write_text(json.dumps(report, indent=1))

    # ---- markdown --------------------------------------------------------- #
    name = {"chatgpt": "ChatGPT", "claude": "Claude", "gemini": "Gemini", ANY: "Any tool (union)"}

    def fmt(x):
        return "–" if x is None else f"{x}%"

    md = ["# Stage 4 — Coverage gaps of the pruned test suite", "",
          "Each module of stage3/pruned_tests/ run alone under pytest-cov (branch coverage). Numbers are "
          "over the bodies of the functions under test (stage1/dataset.json). *Suite* = covered by any "
          "test of the tool; *own* = covered by the function's own test module.", "",
          "| Tool | Functions | Line cov. (suite) | Branch cov. (suite) | Line cov. (own) | Branch cov. (own) "
          "| Fully covered | Partly | Not covered | Missed lines | Missed branches |",
          "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in per_tool:
        md.append(f"| {name[r['tool']]} | {r['functions']:,} | {fmt(r['line_pct'])} | {fmt(r['branch_pct'])} | "
                  f"{fmt(r['own_line_pct'])} | {fmt(r['own_branch_pct'])} | {r['full']:,} | {r['partial']:,} | "
                  f"{r['uncovered']:,} | {r['missing_lines']:,} | {r['missing_branches']:,} |")
    md += ["", "## Per project (suite coverage, lines / branches)", "",
           "| Project | " + " | ".join(name[t] for t in all_tools) + " |",
           "|---|" + "---:|" * len(all_tools)]
    for p in projects_out:
        md.append(f"| {p['project']} | " + " | ".join(
            f"{fmt(p['summary'][t]['line_pct'])} / {fmt(p['summary'][t]['branch_pct'])}" for t in all_tools) + " |")
    md += ["", "## Test module runs", ""]
    for r in per_tool:
        if r["tool"] != ANY:
            md.append(f"- {name[r['tool']]}: {r['runs']['modules']:,} modules, status {r['runs']['status']}, "
                      f"tests {r['runs']['tests']}")
    if not_found:
        md += ["", f"{len(not_found)} functions could not be located in their source file: "
               + ", ".join(f"`{x}`" for x in not_found[:20])]
    (OUT_DIR / "stage4_summary.md").write_text("\n".join(md) + "\n")

    print("\n".join(md[4:6 + len(per_tool)]))
    print(f"Runtime {time.time() - t0:.0f}s. Outputs in stage4/: coverage_report.json, stage4_summary.md")


if __name__ == "__main__":
    main()
