import pytest

import black.handle_ipynb_magics as ipynb_magics
from black.handle_ipynb_magics import Replacement
from black.report import NothingChanged

from black.handle_ipynb_magics import unmask_cell


# When black is compiled with mypyc, calls between functions of the same module
# bypass module attributes, so ``mask_cell`` cannot be replaced from outside.
IS_COMPILED = not ipynb_magics.__file__.endswith(".py")
needs_patchable_mask_cell = pytest.mark.skipif(
    IS_COMPILED, reason="mask_cell cannot be monkeypatched in compiled black"
)


# ---------- Helpers ----------

@pytest.fixture
def fake_mask_cell(monkeypatch):
    """Replace mask_cell with a stub that returns preset replacements."""
    state = {"result": [], "calls": [], "raise": None}

    def stub(src):
        state["calls"].append(src)
        if state["raise"] is not None:
            raise state["raise"]
        return src, list(state["result"])

    monkeypatch.setattr(ipynb_magics, "mask_cell", stub)
    return state


def rep(mask, src):
    return Replacement(mask=mask, src=src)


# ---------- No replacements ----------

def test_no_replacements_returns_source_unchanged():
    assert unmask_cell("foo = bar\n", []) == "foo = bar\n"


def test_no_replacements_empty_source():
    assert unmask_cell("", []) == ""


def test_no_replacements_returns_same_object():
    src = "x = 1"
    assert unmask_cell(src, []) is src


def test_no_replacements_with_invalid_python_is_fine():
    assert unmask_cell("%%time\nfoo(", []) == "%%time\nfoo("


@needs_patchable_mask_cell
def test_no_replacements_does_not_call_mask_cell(fake_mask_cell):
    unmask_cell("x = 1", [])
    assert fake_mask_cell["calls"] == []


# ---------- Mask count checks (no mask_cell involved) ----------

def test_missing_mask_raises_nothing_changed():
    with pytest.raises(NothingChanged):
        unmask_cell("foo = bar\n", [rep('"abc123"', "%%time")])


def test_duplicate_mask_raises_nothing_changed():
    src = '"abc"\n"abc"\n'
    with pytest.raises(NothingChanged):
        unmask_cell(src, [rep('"abc"', "%time")])


def test_mask_in_empty_source_raises_nothing_changed():
    with pytest.raises(NothingChanged):
        unmask_cell("", [rep("MASK", "%ls")])


def test_second_replacement_missing_raises_nothing_changed():
    src = "MASK_A\nx = 1\n"
    with pytest.raises(NothingChanged):
        unmask_cell(src, [rep("MASK_A", "%ls"), rep("MASK_B", "%pwd")])


def test_mask_reintroduced_by_earlier_replacement_raises():
    # The first replacement's source contains the second mask a second time.
    src = "A\nB\n"
    with pytest.raises(NothingChanged):
        unmask_cell(src, [rep("A", "B"), rep("B", "%ls")])


def test_empty_mask_counts_many_occurrences():
    with pytest.raises(NothingChanged):
        unmask_cell("abc", [rep("", "%ls")])


# ---------- Verification with the real mask_cell (no IPython needed) ----------

def test_unmasked_plain_python_mismatch_raises_nothing_changed():
    # After unmasking, the source is valid Python, so mask_cell finds no magics
    # and the replacement list no longer matches.
    with pytest.raises(NothingChanged):
        unmask_cell("MASK\n", [rep("MASK", "x = 1")])


def test_nothing_changed_is_exception_subclass():
    assert issubclass(NothingChanged, Exception)


# ---------- Successful unmasking (mask_cell stubbed) ----------

@needs_patchable_mask_cell
def test_cell_magic_is_restored(fake_mask_cell):
    fake_mask_cell["result"] = [rep("other", "%%time")]
    src = '"9b20"\nfoo = bar\n'
    result = unmask_cell(src, [rep('"9b20"', "%%time")])
    assert result == "%%time\nfoo = bar\n"


@needs_patchable_mask_cell
def test_line_magic_is_restored(fake_mask_cell):
    fake_mask_cell["result"] = [rep("m", "%matplotlib inline")]
    src = 'x = 1\n"abc"\ny = 2\n'
    result = unmask_cell(src, [rep('"abc"', "%matplotlib inline")])
    assert result == "x = 1\n%matplotlib inline\ny = 2\n"


@needs_patchable_mask_cell
def test_multiple_replacements_restored_in_order(fake_mask_cell):
    fake_mask_cell["result"] = [rep("1", "%%time"), rep("2", "%ls")]
    src = "M1\nM2\nx = 1\n"
    result = unmask_cell(src, [rep("M1", "%%time"), rep("M2", "%ls")])
    assert result == "%%time\n%ls\nx = 1\n"


@needs_patchable_mask_cell
def test_mask_cell_called_with_unmasked_source(fake_mask_cell):
    fake_mask_cell["result"] = [rep("m", "%ls")]
    unmask_cell("MASK\n", [rep("MASK", "%ls")])
    assert fake_mask_cell["calls"] == ["%ls\n"]


@needs_patchable_mask_cell
def test_mask_cell_called_once(fake_mask_cell):
    fake_mask_cell["result"] = [rep("a", "%a"), rep("b", "%b")]
    unmask_cell("A\nB\n", [rep("A", "%a"), rep("B", "%b")])
    assert len(fake_mask_cell["calls"]) == 1


@needs_patchable_mask_cell
def test_only_src_values_compared_not_masks(fake_mask_cell):
    fake_mask_cell["result"] = [rep("completely different mask", "%ls")]
    assert unmask_cell("MASK", [rep("MASK", "%ls")]) == "%ls"


@needs_patchable_mask_cell
def test_mask_replaced_inside_line(fake_mask_cell):
    fake_mask_cell["result"] = [rep("m", "!ls")]
    result = unmask_cell("files = MASK\n", [rep("MASK", "!ls")])
    assert result == "files = !ls\n"


@needs_patchable_mask_cell
def test_replacement_with_empty_src(fake_mask_cell):
    fake_mask_cell["result"] = [rep("m", "")]
    assert unmask_cell("aMASKb", [rep("MASK", "")]) == "ab"


@needs_patchable_mask_cell
def test_replacements_list_not_modified(fake_mask_cell):
    fake_mask_cell["result"] = [rep("m", "%ls")]
    replacements = [rep("MASK", "%ls")]
    unmask_cell("MASK", replacements)
    assert replacements == [rep("MASK", "%ls")]


# ---------- Verification failures (mask_cell stubbed) ----------

@needs_patchable_mask_cell
def test_syntax_error_from_mask_cell_raises_nothing_changed(fake_mask_cell):
    fake_mask_cell["raise"] = SyntaxError("bad")
    with pytest.raises(NothingChanged):
        unmask_cell("MASK", [rep("MASK", "%ls")])


@needs_patchable_mask_cell
def test_syntax_error_cause_is_suppressed(fake_mask_cell):
    fake_mask_cell["raise"] = SyntaxError("bad")
    with pytest.raises(NothingChanged) as info:
        unmask_cell("MASK", [rep("MASK", "%ls")])
    assert info.value.__cause__ is None
    assert info.value.__suppress_context__ is True


@needs_patchable_mask_cell
def test_other_errors_from_mask_cell_propagate(fake_mask_cell):
    fake_mask_cell["raise"] = ValueError("other")
    with pytest.raises(ValueError, match="other"):
        unmask_cell("MASK", [rep("MASK", "%ls")])


@needs_patchable_mask_cell
def test_magic_no_longer_recognised_raises_nothing_changed(fake_mask_cell):
    fake_mask_cell["result"] = []
    with pytest.raises(NothingChanged):
        unmask_cell("x = (\n    MASK\n)\n", [rep("MASK", "%time foo()")])


@needs_patchable_mask_cell
def test_different_magic_found_raises_nothing_changed(fake_mask_cell):
    fake_mask_cell["result"] = [rep("m", "%pwd")]
    with pytest.raises(NothingChanged):
        unmask_cell("MASK", [rep("MASK", "%ls")])


@needs_patchable_mask_cell
def test_extra_magic_found_raises_nothing_changed(fake_mask_cell):
    fake_mask_cell["result"] = [rep("a", "%ls"), rep("b", "%pwd")]
    with pytest.raises(NothingChanged):
        unmask_cell("MASK", [rep("MASK", "%ls")])


@needs_patchable_mask_cell
def test_magics_in_different_order_raise_nothing_changed(fake_mask_cell):
    fake_mask_cell["result"] = [rep("b", "%pwd"), rep("a", "%ls")]
    with pytest.raises(NothingChanged):
        unmask_cell("A\nB\n", [rep("A", "%ls"), rep("B", "%pwd")])


@needs_patchable_mask_cell
def test_count_check_happens_before_mask_cell(fake_mask_cell):
    with pytest.raises(NothingChanged):
        unmask_cell("no mask here", [rep("MASK", "%ls")])
    assert fake_mask_cell["calls"] == []


# ---------- Invalid inputs ----------

def test_none_src_with_replacements_raises():
    with pytest.raises((AttributeError, TypeError)):
        unmask_cell(None, [rep("MASK", "%ls")])


def test_replacement_without_mask_attribute_raises():
    with pytest.raises((AttributeError, TypeError)):
        unmask_cell("MASK", ["MASK"])


def test_none_replacements_raises_type_error():
    with pytest.raises(TypeError):
        unmask_cell("x = 1", None)


def test_non_string_mask_raises_type_error():
    with pytest.raises(TypeError):
        unmask_cell("x = 1", [rep(1, "%ls")])


def test_missing_arguments_raise_type_error():
    with pytest.raises(TypeError):
        unmask_cell("x = 1")


def test_replacement_is_frozen():
    r = rep("MASK", "%ls")
    with pytest.raises(Exception):
        r.mask = "other"
