#!/usr/bin/env python3
"""
Stage 2 — AST semantic redundancy detection and pruning.

Reads every generated test module under generated_tests/<tool>/<project>/*.py,
turns every test case into a normalized "execution path signature", groups
identical signatures, keeps the first test of each group and marks the rest
as redundant. Pruned copies of the test modules are written for Stage 3.

Unit of analysis
----------------
One test case = one pytest item. A plain ``def test_x()`` is one case; a
function with ``@pytest.mark.parametrize`` is expanded into one case per
parameter set, with the parameter values substituted into the body. This is
why the total matches pytest's collected count (29,252) and not the number of
``def test_*`` functions (26,965).

Scope of comparison
-------------------
Redundancy is decided within one test module (= one tool x one function under
test). Tests for different functions, or written by different tools, are
never merged: each tool's suite is pruned on its own. Cross-tool overlap is
reported separately and removes nothing.

Signature levels (each one is coarser than the one before)
----------------------------------------------------------
L1 exact      Same code once comments, docstrings, formatting and the test's
              own name are ignored.
L2 semantic   L1 plus: local variable names replaced by position (v0, v1, ...),
              single-use temporaries inlined (``r = f(2); assert r == 4`` ==
              ``assert f(2) == 4``), symmetric comparisons put in a fixed order
              (``x == 4`` == ``4 == x``), runs of call-free asserts sorted.
              Literal values, called functions, attribute names, expected
              exceptions and match patterns are all KEPT, so different inputs,
              edge cases and error conditions always get different
              signatures. ---> THIS LEVEL IS USED FOR PRUNING.
L3 structural L2 with every literal replaced by its type (1 -> <int>). Shown
              for comparison only (it is what backend/main.py's
              extract_path_signature roughly measures); it merges tests that
              use different inputs, so it is NOT used to remove anything.

Structure-only (L3) groups
--------------------------
Tests of one module that share an L3 signature but have more than one L2
signature: same test shape, different inputs. Whether such near-duplicates
are really redundant cannot be decided from the AST, so each group is listed
in stage2_l3_groups.json and handed to Stage 3 (stage3/mutation_prune.py),
which decides with mutation testing.

Usage
-----
    python stage2/ast_prune.py                 # analyze + write pruned suite
    python stage2/ast_prune.py --no-write      # analyze only
    python stage2/ast_prune.py --tool claude   # one tool only
"""
from __future__ import annotations

import argparse
import ast
import copy
import csv
import hashlib
import itertools
import json
import re
import sys
import warnings
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)

ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = ROOT / "generated_tests"
OUT_DIR = ROOT / "stage2"

# Builtins whose call cannot have side effects that would change meaning when
# a temporary is inlined past them.
PURE_CALLS = {
    "len", "isinstance", "issubclass", "type", "str", "int", "float", "bool",
    "list", "dict", "set", "tuple", "frozenset", "sorted", "round", "abs",
    "repr", "sum", "min", "max", "any", "all", "hasattr", "getattr", "id",
    "approx",  # pytest.approx
}
SYMMETRIC_OPS = (ast.Eq, ast.NotEq, ast.Is, ast.IsNot)
NO_VALUE = object()


# --------------------------------------------------------------------------- #
# Data model
# --------------------------------------------------------------------------- #
@dataclass
class TestCase:
    tool: str
    project: str
    module: str            # path relative to generated_tests
    func: str              # test function name
    case: int | None       # parametrize case index (None = not parametrized)
    lineno: int
    sig: dict = field(default_factory=dict)   # level -> hash
    status: str = "unique"                    # unique | redundant
    duplicate_of: str | None = None
    prunable: bool = True                     # False -> can be counted but not cut out of the file

    @property
    def id(self) -> str:
        suffix = f"[{self.case}]" if self.case is not None else ""
        return f"{self.module}::{self.func}{suffix}"


# --------------------------------------------------------------------------- #
# Parametrize expansion
# --------------------------------------------------------------------------- #
def _is_parametrize(dec: ast.expr) -> bool:
    return (isinstance(dec, ast.Call)
            and isinstance(dec.func, ast.Attribute)
            and dec.func.attr == "parametrize")


def _param_names(node: ast.expr) -> list[str] | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [n.strip() for n in node.value.split(",") if n.strip()]
    if isinstance(node, (ast.List, ast.Tuple)):
        if all(isinstance(e, ast.Constant) and isinstance(e.value, str) for e in node.elts):
            return [e.value for e in node.elts]
    return None


def _unwrap_param(elt: ast.expr) -> ast.expr:
    """pytest.param(a, b, id=..., marks=...) -> (a, b)."""
    if (isinstance(elt, ast.Call) and isinstance(elt.func, (ast.Attribute, ast.Name))
            and getattr(elt.func, "attr", getattr(elt.func, "id", None)) == "param"):
        if len(elt.args) == 1:
            return elt.args[0]
        return ast.Tuple(elts=list(elt.args), ctx=ast.Load())
    return elt


def expand_parametrize(fn: ast.FunctionDef):
    """
    Return (cases, prunable_elements).
    cases: list of {argname: value_ast} (one per pytest item), or None if the
           decorators cannot be expanded statically.
    prunable_elements: for a single literal parametrize, the list-element AST
           nodes aligned with cases (so a case can be deleted from the file).
    """
    decs = [d for d in fn.decorator_list if _is_parametrize(d)]
    if not decs:
        return [{}], None
    axes = []
    elements = None
    for dec in decs:
        if any(k.arg == "indirect" for k in dec.keywords) or len(dec.args) < 2:
            return None, None
        names = _param_names(dec.args[0])
        values = dec.args[1]
        if names is None or not isinstance(values, (ast.List, ast.Tuple)):
            return None, None
        axis = []
        for elt in values.elts:
            v = _unwrap_param(elt)
            if len(names) == 1:
                axis.append({names[0]: v})
            elif isinstance(v, (ast.Tuple, ast.List)) and len(v.elts) == len(names):
                axis.append(dict(zip(names, v.elts)))
            else:
                return None, None
        axes.append(axis)
        elements = values.elts
    # pytest applies the decorator closest to the function first
    cases = [dict(itertools.chain.from_iterable(d.items() for d in combo))
             for combo in itertools.product(*reversed(axes))]
    return cases, (elements if len(decs) == 1 else None)


class _Substitute(ast.NodeTransformer):
    def __init__(self, mapping):
        self.mapping = mapping

    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load) and node.id in self.mapping:
            return copy.deepcopy(self.mapping[node.id])
        return node


# --------------------------------------------------------------------------- #
# Normalization
# --------------------------------------------------------------------------- #
def strip_docstring(body: list[ast.stmt]) -> list[ast.stmt]:
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) \
            and isinstance(body[0].value.value, str):
        body = body[1:]
    return body or [ast.Pass()]


def bound_names(fn_body: list[ast.stmt], params: list[str]) -> list[str]:
    """Local names, in order of first binding."""
    seen: dict[str, None] = dict.fromkeys(params)
    for node in ast.walk(ast.Module(body=fn_body, type_ignores=[])):
        if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            seen.setdefault(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            seen.setdefault(node.name)
        elif isinstance(node, ast.ExceptHandler) and node.name:
            seen.setdefault(node.name)
        elif isinstance(node, ast.arg):
            seen.setdefault(node.arg)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for a in node.names:
                seen.setdefault((a.asname or a.name).split(".")[0])
    return list(seen)


def _calls_ok(node: ast.AST, skip: ast.AST | None = None) -> bool:
    """True if every call in node (outside `skip`) is a known-pure builtin."""
    for n in ast.walk(node):
        if n is skip:
            continue
        if isinstance(n, ast.Call):
            f = n.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else None
            if name not in PURE_CALLS:
                return False
    return True


def inline_temporaries(body: list[ast.stmt]) -> list[ast.stmt]:
    """
    `x = <expr>` followed by a statement that is the only user of x, and that
    does nothing else with side effects -> substitute <expr> into it.
    """
    body = list(body)
    changed = True
    while changed:
        changed = False
        for i in range(len(body) - 1):
            st, nxt = body[i], body[i + 1]
            if not (isinstance(st, ast.Assign) and len(st.targets) == 1
                    and isinstance(st.targets[0], ast.Name)):
                continue
            if not isinstance(nxt, (ast.Assert, ast.Expr, ast.Assign, ast.Return)):
                continue
            name = st.targets[0].id
            uses = [n for s in body[i + 1:] for n in ast.walk(s)
                    if isinstance(n, ast.Name) and n.id == name]
            if len(uses) != 1 or not isinstance(uses[0].ctx, ast.Load):
                continue
            if not any(n is uses[0] for n in ast.walk(nxt)):
                continue
            if not _calls_ok(nxt):
                continue
            # also: the value must not reference a name rebound by nxt
            value_names = {n.id for n in ast.walk(st.value) if isinstance(n, ast.Name)}
            if isinstance(nxt, ast.Assign) and any(
                    isinstance(t, ast.Name) and t.id in value_names for t in nxt.targets):
                continue
            new_nxt = _Substitute({name: st.value}).visit(copy.deepcopy(nxt))
            body[i:i + 2] = [new_nxt]
            changed = True
            break
    return body


class _Canonicalize(ast.NodeTransformer):
    """Rename locals by position; order symmetric comparisons; drop names of nested defs."""

    def __init__(self, rename: dict[str, str]):
        self.rename = rename

    def visit_Name(self, node):
        if node.id in self.rename:
            return ast.copy_location(ast.Name(id=self.rename[node.id], ctx=node.ctx), node)
        return node

    def visit_arg(self, node):
        if node.arg in self.rename:
            node.arg = self.rename[node.arg]
        node.annotation = None
        return node

    def visit_FunctionDef(self, node):
        self.generic_visit(node)
        node.name = self.rename.get(node.name, node.name)
        node.body = strip_docstring(node.body)
        node.returns = None
        return node

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_ClassDef(self, node):
        self.generic_visit(node)
        node.name = self.rename.get(node.name, node.name)
        node.body = strip_docstring(node.body)
        return node

    def visit_ExceptHandler(self, node):
        self.generic_visit(node)
        if node.name in self.rename:
            node.name = self.rename[node.name]
        return node

    def visit_alias(self, node):
        if node.asname and node.asname in self.rename:
            node.asname = self.rename[node.asname]
        return node

    def visit_Compare(self, node):
        self.generic_visit(node)
        if len(node.ops) == 1 and isinstance(node.ops[0], SYMMETRIC_OPS):
            a, b = node.left, node.comparators[0]
            if ast.dump(a) > ast.dump(b):
                node.left, node.comparators = b, [a]
        return node


def sort_pure_asserts(body: list[ast.stmt]) -> list[ast.stmt]:
    """Order inside a run of consecutive asserts that call no user code is irrelevant."""
    out, run = [], []

    def flush():
        out.extend(sorted(run, key=ast.dump))
        run.clear()

    for st in body:
        if isinstance(st, ast.Assert) and _calls_ok(st):
            run.append(st)
        else:
            flush()
            out.append(st)
    flush()
    return out


class _EraseLiterals(ast.NodeTransformer):
    def visit_Constant(self, node):
        return ast.Name(id=f"<{type(node.value).__name__}>", ctx=ast.Load())


def _h(tree: ast.AST) -> str:
    return hashlib.sha1(ast.dump(tree, annotate_fields=False).encode()).hexdigest()[:16]


def signatures(fn: ast.FunctionDef, binding: dict[str, ast.expr], fixtures: list[str]) -> dict:
    """Compute the L1/L2/L3 signature hashes of one test case."""
    body = strip_docstring(copy.deepcopy(fn.body))
    if binding:
        body = [_Substitute(binding).visit(s) for s in body]
    # decorators other than parametrize change behaviour (skip, xfail, ...)
    decos = [copy.deepcopy(d) for d in fn.decorator_list if not _is_parametrize(d)]
    # fixtures are requested by name, so their names are meaningful; order is not
    fixtures = sorted(fixtures)

    l1 = ast.Module(body=[ast.Expr(ast.List(elts=decos, ctx=ast.Load())),
                          ast.Expr(ast.Constant(tuple(fixtures)))] + body, type_ignores=[])
    sig = {"L1": _h(l1)}

    body2 = inline_temporaries(body)
    locals_ = [n for n in bound_names(body2, []) if n not in fixtures]
    rename = {n: f"v{i}" for i, n in enumerate(locals_)}
    canon = _Canonicalize(rename)
    body2 = [canon.visit(s) for s in body2]
    body2 = sort_pure_asserts(body2)
    l2 = ast.Module(body=[ast.Expr(ast.List(elts=decos, ctx=ast.Load())),
                          ast.Expr(ast.Constant(tuple(fixtures)))] + body2, type_ignores=[])
    sig["L2"] = _h(l2)
    sig["L3"] = _h(_EraseLiterals().visit(copy.deepcopy(l2)))
    return sig


# --------------------------------------------------------------------------- #
# Per-module analysis
# --------------------------------------------------------------------------- #
def test_functions(tree: ast.Module):
    """Top-level test functions and test methods of Test* classes."""
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
            yield None, node
        elif isinstance(node, ast.ClassDef) and node.name.startswith("Test"):
            for sub in node.body:
                if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)) and sub.name.startswith("test"):
                    yield node.name, sub


def module_plan(path: Path, tool: str, project: str):
    """
    Parse one test module into (source, cases, plan) without deciding anything.
    plan: one (cases of fn, fn node, prunable parametrize elements) per test fn,
    in the form prune_source() expects. Also used by Stage 3.
    """
    rel = str(path.relative_to(TESTS_DIR))
    src = path.read_text()
    tree = ast.parse(src)
    cases: list[TestCase] = []
    plan = []   # (TestCase list for fn, fn node, prunable elements)
    for cls, fn in test_functions(tree):
        name = f"{cls}::{fn.name}" if cls else fn.name
        arg_names = [a.arg for a in fn.args.args if a.arg != "self"]
        bindings, elements = expand_parametrize(fn)
        expandable = bindings is not None
        if not expandable:
            bindings = [{}]
        fn_cases = []
        for k, binding in enumerate(bindings):
            fixtures = [a for a in arg_names if a not in binding]
            tc = TestCase(tool, project, rel, name,
                          k if len(bindings) > 1 or binding else None, fn.lineno)
            tc.sig = signatures(fn, binding, fixtures)
            if not expandable:
                # unknown number of items; never merge it with anything
                tc.sig = {lvl: f"opaque:{rel}:{name}" for lvl in ("L1", "L2", "L3")}
            fn_cases.append(tc)
        cases.extend(fn_cases)
        plan.append((fn_cases, fn, elements))
    return src, cases, plan


def analyze_module(path: Path, tool: str, project: str, also_remove: dict | None = None):
    """
    also_remove: {test id: reason} of extra tests to cut (Stage 3 decisions);
    they get status "redundant" with duplicate_of set to the reason.
    """
    src, cases, plan = module_plan(path, tool, project)

    # first occurrence wins, in file order
    first: dict[str, TestCase] = {}
    for tc in cases:
        key = tc.sig["L2"]
        if key in first:
            tc.status, tc.duplicate_of = "redundant", first[key].id
        else:
            first[key] = tc
    for tc in cases:
        if also_remove and tc.status == "unique" and tc.id in also_remove:
            tc.status, tc.duplicate_of = "redundant", also_remove[tc.id]

    # level-wise counts (how many would be redundant at each level)
    level_red = {}
    for lvl in ("L1", "L2", "L3"):
        c = Counter(tc.sig[lvl] for tc in cases)
        level_red[lvl] = sum(n - 1 for n in c.values())

    pruned_src = prune_source(src, plan)
    return cases, level_red, pruned_src


def prune_source(src: str, plan) -> str:
    """Delete redundant tests (whole functions, or single parametrize entries)."""
    lines = src.splitlines(keepends=True)
    offsets = [0]
    for ln in lines:
        offsets.append(offsets[-1] + len(ln))

    def pos(lineno, col):  # (1-based line, utf8 col) -> str index
        line = lines[lineno - 1]
        return offsets[lineno - 1] + len(line.encode()[:col].decode(errors="ignore"))

    cuts = []  # (start, end) string spans
    for fn_cases, fn, elements in plan:
        red = [tc.status == "redundant" for tc in fn_cases]
        if all(red):
            start_line = min([fn.lineno] + [d.lineno for d in fn.decorator_list])
            cuts.append((offsets[start_line - 1], offsets[fn.end_lineno]))
        elif any(red):
            if elements is not None and len(elements) == len(fn_cases):
                for tc, el in zip(fn_cases, elements):
                    if tc.status == "redundant":
                        s, e = pos(el.lineno, el.col_offset), pos(el.end_lineno, el.end_col_offset)
                        # swallow the trailing comma
                        rest = src[e:]
                        stripped = rest.lstrip(" \t")
                        if stripped.startswith(","):
                            e += len(rest) - len(stripped) + 1
                        cuts.append((s, e))
            else:
                # stacked parametrize: a single case cannot be removed on its own
                for tc in fn_cases:
                    if tc.status == "redundant":
                        tc.prunable = False
    out = src
    for s, e in sorted(cuts, reverse=True):
        out = out[:s] + out[e:]
    return out


# --------------------------------------------------------------------------- #
# Structure-only (L3) groups -> input of Stage 3
# --------------------------------------------------------------------------- #
def target_ids() -> dict[str, str]:
    """Test file stem -> function id in stage1/dataset.json (Stage 1 replaced
    every character outside [A-Za-z0-9_] in the id by '_' to name the file)."""
    dataset = ROOT / "stage1" / "dataset.json"
    if not dataset.exists():
        return {}
    ids = [f["id"] for f in json.loads(dataset.read_text())["functions"]]
    return {"test_" + re.sub(r"[^A-Za-z0-9_]", "_", i): i for i in ids}


def l3_groups(all_cases: list[TestCase]) -> list[dict]:
    """
    Groups of tests in one module with the same L3 (structural) signature but
    more than one L2 (semantic) signature, i.e. same shape with different
    inputs. Groups that collapse to one L2 signature are plain L2 duplicates
    and are already pruned, so they are not listed. Members keep their Stage 2
    status: only members with status "unique" are still in the pruned suite.
    """
    by_key = defaultdict(list)
    for tc in all_cases:
        if tc.sig["L3"].startswith("opaque:"):
            continue
        by_key[(tc.module, tc.sig["L3"])].append(tc)
    targets = target_ids()
    groups = []
    for (module, sig3), members in by_key.items():
        if len(members) < 2 or len({tc.sig["L2"] for tc in members}) < 2:
            continue
        first = members[0]
        groups.append({
            "module": module, "tool": first.tool, "project": first.project,
            "target": targets.get(Path(module).stem, Path(module).stem[len("test_"):]),
            "L3": sig3,
            "size": len(members),
            "distinct_L2": len({tc.sig["L2"] for tc in members}),
            "members": [{
                "id": tc.id, "func": tc.func, "case": tc.case, "line": tc.lineno,
                "L2": tc.sig["L2"], "status": tc.status, "duplicate_of": tc.duplicate_of,
                "prunable": tc.prunable,
            } for tc in members],
        })
    groups.sort(key=lambda g: (g["module"], g["members"][0]["line"], g["members"][0]["id"]))
    for i, g in enumerate(groups, 1):
        g["group_id"] = f"L3-{i:05d}"
    return [{"group_id": g.pop("group_id"), **g} for g in groups]


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #
def pct(a, b):
    return round(100 * a / b, 2) if b else 0.0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tool", action="append", help="only this tool (repeatable)")
    ap.add_argument("--no-write", action="store_true", help="do not write the pruned suite")
    ap.add_argument("--out", type=Path, default=OUT_DIR)
    args = ap.parse_args()

    files = sorted(TESTS_DIR.glob("*/*/*.py"))
    if args.tool:
        files = [f for f in files if f.parts[-3] in args.tool]

    all_cases: list[TestCase] = []
    stats = defaultdict(lambda: Counter())   # (tool, project) -> counts
    parse_errors = []
    pruned_dir = args.out / "pruned_tests"

    for i, f in enumerate(files, 1):
        tool, project = f.parts[-3], f.parts[-2]
        try:
            cases, level_red, pruned = analyze_module(f, tool, project)
        except SyntaxError as e:
            parse_errors.append({"module": str(f.relative_to(TESTS_DIR)), "error": str(e)})
            continue
        all_cases.extend(cases)
        s = stats[(tool, project)]
        s["modules"] += 1
        s["tests"] += len(cases)
        s["redundant"] += sum(tc.status == "redundant" for tc in cases)
        s["not_prunable"] += sum(tc.status == "redundant" and not tc.prunable for tc in cases)
        for lvl, n in level_red.items():
            s[f"red_{lvl}"] += n
        if not args.no_write:
            dst = pruned_dir / f.relative_to(TESTS_DIR)
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(pruned)
            ast.parse(pruned)  # pruned module must still be valid Python
        if i % 250 == 0:
            print(f"  {i}/{len(files)} modules", file=sys.stderr)

    # ---- cross-tool overlap (informational) ----------------------------- #
    # same function under test (module name minus tool dir) + same L2 signature
    by_target = defaultdict(lambda: defaultdict(set))
    for tc in all_cases:
        target = tc.module.split("/", 1)[1]
        by_target[target][tc.sig["L2"]].add(tc.tool)
    cross = Counter()
    for sigs in by_target.values():
        for tools in sigs.values():
            if len(tools) > 1:
                cross[" & ".join(sorted(tools))] += 1

    # ---- aggregate -------------------------------------------------------- #
    def row(label, tool, project, s):
        t = s["tests"]
        return {
            "tool": tool, "project": project, "modules": s["modules"], "tests": t,
            "exact_dup_L1": s["red_L1"], "semantic_dup_L2": s["red_L2"],
            "structural_L3_reference_only": s["red_L3"],
            "removed": s["redundant"], "kept": t - s["redundant"],
            "reduction_pct": pct(s["redundant"], t),
            "L3_reduction_pct_reference_only": pct(s["red_L3"], t),
        }

    rows = [row(None, tool, proj, s) for (tool, proj), s in sorted(stats.items())]
    per_tool = defaultdict(Counter)
    for (tool, _), s in stats.items():
        per_tool[tool].update(s)
    total = Counter()
    for s in per_tool.values():
        total.update(s)
    tool_rows = [row(None, t, "ALL", s) for t, s in sorted(per_tool.items())]
    total_row = row(None, "ALL", "ALL", total)

    args.out.mkdir(parents=True, exist_ok=True)
    fields = list(total_row)
    with open(args.out / "stage2_summary.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows + tool_rows + [total_row])

    report = {
        "method": "AST execution-path signature, L2 semantic level, per-module, first occurrence kept",
        "totals": total_row,
        "per_tool": tool_rows,
        "per_project": rows,
        "cross_tool_overlap_L2": dict(cross),
        "parse_errors": parse_errors,
        "not_prunable_note": "redundant cases inside stacked parametrize decorators are counted but left in the pruned files",
        "tests": [{
            "id": tc.id, "tool": tc.tool, "project": tc.project, "line": tc.lineno,
            "status": tc.status, "duplicate_of": tc.duplicate_of,
            "prunable": tc.prunable, "sig": tc.sig,
        } for tc in all_cases],
    }
    (args.out / "stage2_redundancy_report.json").write_text(json.dumps(report, indent=1))

    # ---- structure-only groups for Stage 3 ------------------------------- #
    groups3 = l3_groups(all_cases)
    g3_tool = Counter(g["tool"] for g in groups3)
    g3_members = Counter()
    for g in groups3:
        g3_members[g["tool"]] += sum(m["status"] == "unique" for m in g["members"])
    (args.out / "stage2_l3_groups.json").write_text(json.dumps({
        "description": "Structure-only near-duplicate groups (same L3, more than one L2 signature), "
                       "one per module and L3 signature. Input of Stage 3 mutation testing.",
        "totals": {"groups": len(groups3), "modules": len({g["module"] for g in groups3}),
                   "members_kept_by_stage2": sum(g3_members.values())},
        "per_tool": {t: {"groups": g3_tool[t], "members_kept_by_stage2": g3_members[t]}
                     for t in sorted(g3_tool)},
        "groups": groups3,
    }, indent=1))

    # ---- markdown --------------------------------------------------------- #
    md = ["# Stage 2 — AST semantic redundancy", "",
          "| Tool | Tests | L1 exact | L2 semantic (removed) | Kept | Reduction | L3 structural (reference) |",
          "|---|---:|---:|---:|---:|---:|---:|"]
    for r in tool_rows + [total_row]:
        md.append(f"| {r['tool']} | {r['tests']:,} | {r['exact_dup_L1']:,} | {r['removed']:,} | "
                  f"{r['kept']:,} | {r['reduction_pct']}% | {r['structural_L3_reference_only']:,} "
                  f"({r['L3_reduction_pct_reference_only']}%) |")
    md += ["", "## Per project", "",
           "| Tool | Project | Tests | Removed | Reduction |", "|---|---|---:|---:|---:|"]
    for r in rows:
        md.append(f"| {r['tool']} | {r['project']} | {r['tests']:,} | {r['removed']:,} | {r['reduction_pct']}% |")
    md += ["", "## Structure-only (L3) groups for Stage 3", "",
           "Same test shape, different inputs. Nothing removed here; Stage 3 checks each group "
           "with mutation testing. Listed in `stage2_l3_groups.json`.", "",
           "| Tool | Groups | Tests in groups (kept by Stage 2) |", "|---|---:|---:|"]
    for t in sorted(g3_tool):
        md.append(f"| {t} | {g3_tool[t]:,} | {g3_members[t]:,} |")
    md.append(f"| ALL | {len(groups3):,} | {sum(g3_members.values()):,} |")
    md += ["", "## Cross-tool overlap (same function, same L2 signature; nothing removed)", ""]
    md += [f"- {k}: {v:,}" for k, v in cross.most_common()] or ["- none"]
    (args.out / "stage2_summary.md").write_text("\n".join(md) + "\n")

    # ---- console ---------------------------------------------------------- #
    print("\n".join(md[:4 + len(tool_rows) + 1]))
    print(f"\nModules: {total['modules']:,}   parse errors: {len(parse_errors)}   "
          f"redundant but not cut (stacked parametrize): {total['not_prunable']}")
    print(f"Structure-only (L3) groups for Stage 3: {len(groups3):,} "
          f"in {len({g['module'] for g in groups3}):,} modules")
    print(f"Outputs in {args.out.relative_to(ROOT)}/: stage2_summary.md, stage2_summary.csv, "
          f"stage2_redundancy_report.json, stage2_l3_groups.json"
          + ("" if args.no_write else ", pruned_tests/"))


if __name__ == "__main__":
    main()
