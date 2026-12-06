from unittest.mock import patch
import pytest

from black.handle_ipynb_magics import Replacement, unmask_cell
from black.report import NothingChanged


def test_unmask_cell_single_replacement():
    masked_src = '"MASK_1"\nx = 1\n'
    replacements = [Replacement(mask="MASK_1", src="%%time\n")]

    with patch(
        "black.handle_ipynb_magics.mask_cell",
        return_value=(masked_src, replacements),
    ):
        result = unmask_cell(masked_src, replacements)

    assert result == '%%time\nx = 1\n'


def test_unmask_cell_multiple_replacements_in_order():
    masked_src = 'a = "MASK_A"\nb = "MASK_B"\n'
    replacements = [
        Replacement(mask="MASK_A", src="10"),
        Replacement(mask="MASK_B", src="20"),
    ]

    with patch(
        "black.handle_ipynb_magics.mask_cell",
        return_value=(masked_src, replacements),
    ):
        result = unmask_cell(masked_src, replacements)

    assert result == "a = 10\nb = 20\n"


def test_unmask_cell_empty_replacements_edge_case():
    src = "x = 42\n"
    assert unmask_cell(src, []) == "x = 42\n"


def test_unmask_cell_missing_or_duplicate_mask_raises_nothing_changed():
    repl = Replacement(mask="MASK_X", src="foo")

    with pytest.raises(NothingChanged):
        unmask_cell("no mask here\n", [repl])

    with pytest.raises(NothingChanged):
        unmask_cell("MASK_X and MASK_X\n", [repl])


def test_unmask_cell_syntax_error_or_mismatched_remask_raises_nothing_changed():
    masked_src = '"MASK_1"\n'
    replacements = [Replacement(mask="MASK_1", src="%%bash\necho hi")]

    with (
        patch("black.handle_ipynb_magics.mask_cell", side_effect=SyntaxError("bad")),
        pytest.raises(NothingChanged),
    ):
        unmask_cell(masked_src, replacements)

    with (
        patch(
            "black.handle_ipynb_magics.mask_cell",
            return_value=(masked_src, []),
        ),
        pytest.raises(NothingChanged),
    ):
        unmask_cell(masked_src, replacements)


def test_unmask_cell_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(AttributeError):
        unmask_cell("MASK_1", [object()])  # type: ignore[list-item]

    with pytest.raises(AttributeError):
        unmask_cell(None, [Replacement(mask="M", src="s")])  # type: ignore[arg-type]
