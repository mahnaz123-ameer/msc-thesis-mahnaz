import sys
import types
import pytest
from black.handle_ipynb_magics import mask_cell
from black.handle_ipynb_magics import NothingChanged


def test_mask_cell_valid_python_early_return():
    src = "x = 1\ny = x + 2\n"
    masked, replacements = mask_cell(src)
    assert masked == src
    assert replacements == []


def test_mask_cell_empty_string():
    masked, replacements = mask_cell("")
    assert masked == ""
    assert replacements == []


def test_mask_cell_masks_line_magic_with_mocked_ipython(monkeypatch):
    class FakeTransformerManager:
        def transform_cell(self, cell):
            return cell.replace(
                "%matplotlib inline",
                "get_ipython().run_line_magic('matplotlib', 'inline')",
            )

    fake_mod = types.ModuleType("IPython.core.inputtransformer2")
    fake_mod.TransformerManager = FakeTransformerManager
    monkeypatch.setitem(sys.modules, "IPython", types.ModuleType("IPython"))
    monkeypatch.setitem(sys.modules, "IPython.core", types.ModuleType("IPython.core"))
    monkeypatch.setitem(sys.modules, "IPython.core.inputtransformer2", fake_mod)

    src = "%matplotlib inline\nx = 1"
    masked, replacements = mask_cell(src)
    assert len(replacements) == 1
    assert replacements[0].mask in masked
    assert "get_ipython()" not in masked


def test_mask_cell_unrestorable_syntax_raises_nothing_changed(monkeypatch):
    class FakeTransformerManager:
        def transform_cell(self, cell):
            return "completely_different_code = 1"

    fake_mod = types.ModuleType("IPython.core.inputtransformer2")
    fake_mod.TransformerManager = FakeTransformerManager
    monkeypatch.setitem(sys.modules, "IPython", types.ModuleType("IPython"))
    monkeypatch.setitem(sys.modules, "IPython.core", types.ModuleType("IPython.core"))
    monkeypatch.setitem(sys.modules, "IPython.core.inputtransformer2", fake_mod)

    with pytest.raises(NothingChanged):
        mask_cell("obj?")
