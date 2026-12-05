import pytest

from black.handle_ipynb_magics import unmask_cell


class Replacement:
    def __init__(self, mask, src):
        self.mask = mask
        self.src = src


def test_unmask_single_replacement():
    replacements = [Replacement("MASK123", "%%time")]
    src = "MASK123\nfoo = bar"

    result = unmask_cell(src, replacements)

    assert result == "%%time\nfoo = bar"


def test_unmask_multiple_replacements():
    replacements = [
        Replacement("MASK123", "%%time"),
        Replacement("MASK456", "%matplotlib inline"),
    ]
    src = "MASK123\nMASK456\nfoo = bar"

    result = unmask_cell(src, replacements)

    assert result == "%%time\n%matplotlib inline\nfoo = bar"


def test_unmask_replacement_inside_code():
    replacements = [Replacement("MASK123", "%%time")]
    src = "result = MASK123"

    result = unmask_cell(src, replacements)

    assert result == "result = %%time"


def test_returns_original_source_when_no_replacements():
    src = "foo = bar\nprint(foo)"

    result = unmask_cell(src, [])

    assert result == src


def test_returns_empty_source_when_no_replacements():
    assert unmask_cell("", []) == ""


def test_preserves_source_without_matching_masks_when_no_replacements():
    src = "MASK123\nfoo = bar"

    assert unmask_cell(src, []) == src


def test_raises_nothing_changed_when_mask_is_missing():
    replacements = [Replacement("MISSING", "%%time")]
    src = "foo = bar"

    with pytest.raises(Exception) as exc_info:
        unmask_cell(src, replacements)

    assert exc_info.type.__name__ == "NothingChanged"


def test_raises_nothing_changed_when_mask_occurs_more_than_once():
    replacements = [Replacement("MASK123", "%%time")]
    src = "MASK123\nMASK123"

    with pytest.raises(Exception) as exc_info:
        unmask_cell(src, replacements)

    assert exc_info.type.__name__ == "NothingChanged"


def test_raises_nothing_changed_when_second_mask_is_missing():
    replacements = [
        Replacement("MASK123", "%%time"),
        Replacement("MISSING", "%matplotlib inline"),
    ]
    src = "MASK123\nfoo = bar"

    with pytest.raises(Exception) as exc_info:
        unmask_cell(src, replacements)

    assert exc_info.type.__name__ == "NothingChanged"


def test_raises_nothing_changed_when_second_mask_occurs_more_than_once():
    replacements = [
        Replacement("MASK123", "%%time"),
        Replacement("MASK456", "%matplotlib inline"),
    ]
    src = "MASK123\nMASK456\nMASK456"

    with pytest.raises(Exception) as exc_info:
        unmask_cell(src, replacements)

    assert exc_info.type.__name__ == "NothingChanged"


def test_replaces_masks_in_the_given_order():
    replacements = [
        Replacement("MASK123", "MASK456"),
        Replacement("MASK456", "%%time"),
    ]
    src = "MASK123"

    result = unmask_cell(src, replacements)

    assert result == "%%time"


def test_raises_nothing_changed_when_replacement_causes_duplicate_mask():
    replacements = [
        Replacement("MASK123", "MASK456"),
        Replacement("MASK456", "%%time"),
    ]
    src = "MASK123\nMASK456"

    with pytest.raises(Exception) as exc_info:
        unmask_cell(src, replacements)

    assert exc_info.type.__name__ == "NothingChanged"


def test_raises_nothing_changed_when_unmasking_causes_syntax_error():
    replacements = [Replacement("MASK123", "%%time")]
    src = "MASK123\nif"

    with pytest.raises(Exception) as exc_info:
        unmask_cell(src, replacements)

    assert exc_info.type.__name__ == "NothingChanged"


def test_raises_nothing_changed_when_mask_cell_returns_different_replacements():
    replacements = [Replacement("MASK123", "%%time")]
    src = "MASK123\nfoo = bar"

    # The replacement must still be recognised as the same magic after unmasking.
    # If it is not, unmask_cell rejects the result.
    import black.handle_ipynb_magics as magics

    original_mask_cell = magics.mask_cell

    def different_replacements(source):
        return source, [Replacement("OTHER", "%time")]

    magics.mask_cell = different_replacements
    try:
        with pytest.raises(Exception) as exc_info:
            unmask_cell(src, replacements)

        assert exc_info.type.__name__ == "NothingChanged"
    finally:
        magics.mask_cell = original_mask_cell


def test_accepts_replacement_when_mask_cell_preserves_replacement_sources():
    replacements = [Replacement("MASK123", "%%time")]
    src = "MASK123\nfoo = bar"

    import black.handle_ipynb_magics as magics

    original_mask_cell = magics.mask_cell

    def same_replacements(source):
        return source, [Replacement("NEW_MASK", "%%time")]

    magics.mask_cell = same_replacements
    try:
        result = unmask_cell(src, replacements)
        assert result == "%%time\nfoo = bar"
    finally:
        magics.mask_cell = original_mask_cell


def test_empty_mask_is_rejected():
    replacements = [Replacement("", "%%time")]
    src = "foo = bar"

    with pytest.raises(Exception) as exc_info:
        unmask_cell(src, replacements)

    assert exc_info.type.__name__ == "NothingChanged"


def test_empty_replacement_source_is_handled():
    replacements = [Replacement("MASK123", "")]
    src = "MASK123\nfoo = bar"

    result = unmask_cell(src, replacements)

    assert result == "\nfoo = bar"


def test_replacement_can_restore_multiline_source():
    original = "%%time\nfoo = bar"
    replacements = [Replacement("MASK123", original)]
    src = "MASK123"

    result = unmask_cell(src, replacements)

    assert result == original
