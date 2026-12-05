import pytest

from rich.cells import split_graphemes


def test_empty_string_returns_empty_spans_and_zero_width():
    assert split_graphemes("") == ([], 0)


def test_single_ascii_character():
    assert split_graphemes("A") == ([(0, 1, 1)], 1)


def test_multiple_ascii_characters():
    assert split_graphemes("abc") == (
        [(0, 1, 1), (1, 2, 1), (2, 3, 1)],
        3,
    )


def test_ascii_text_with_spaces():
    assert split_graphemes("hello world") == (
        [
            (0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1),
            (4, 5, 1), (5, 6, 1), (6, 7, 1), (7, 8, 1),
            (8, 9, 1), (9, 10, 1), (10, 11, 1),
        ],
        11,
    )


def test_cjk_characters_have_two_cells_each():
    assert split_graphemes("中文") == (
        [(0, 1, 2), (1, 2, 2)],
        4,
    )


def test_mixed_ascii_and_cjk_characters():
    assert split_graphemes("A界B") == (
        [(0, 1, 1), (1, 2, 2), (2, 3, 1)],
        4,
    )


def test_combining_mark_is_attached_to_previous_character():
    assert split_graphemes("e\u0301") == (
        [(0, 2, 1)],
        1,
    )


def test_multiple_combining_marks_are_attached_to_previous_character():
    assert split_graphemes("a\u0301\u0302") == (
        [(0, 3, 1)],
        1,
    )


def test_combining_mark_at_start_has_zero_width():
    assert split_graphemes("\u0301a") == (
        [(0, 1, 0), (1, 2, 1)],
        1,
    )


def test_multiple_leading_combining_marks():
    assert split_graphemes("\u0301\u0302a") == (
        [(0, 1, 0), (1, 2, 0), (2, 3, 1)],
        1,
    )


def test_zero_width_joiner_combines_adjacent_characters():
    assert split_graphemes("A\u200dB") == (
        [(0, 3, 1)],
        1,
    )


def test_zero_width_joiner_at_start_has_zero_width():
    assert split_graphemes("\u200dA") == (
        [(0, 1, 0), (1, 2, 1)],
        1,
    )


def test_zero_width_joiner_at_end_extends_previous_span():
    assert split_graphemes("A\u200d") == (
        [(0, 2, 1)],
        1,
    )


def test_consecutive_zero_width_joiners():
    spans, width = split_graphemes("\u200d\u200d")
    assert spans == [(0, 1, 0), (1, 2, 0)]
    assert width == 0


def test_variation_selector_at_start_has_zero_width():
    assert split_graphemes("\ufe0fA") == (
        [(0, 1, 0), (1, 2, 1)],
        1,
    )


def test_variation_selector_is_attached_to_previous_character():
    assert split_graphemes("A\ufe0f") == (
        [(0, 2, 2)],
        2,
    )


def test_variation_selector_changes_narrow_character_to_wide():
    assert split_graphemes("❤\ufe0f") == (
        [(0, 2, 2)],
        2,
    )


def test_variation_selector_does_not_change_wide_character():
    assert split_graphemes("界\ufe0f") == (
        [(0, 2, 2)],
        2,
    )


def test_multiple_variation_selectors():
    spans, width = split_graphemes("A\ufe0f\ufe0f")
    assert spans == [(0, 2, 2), (2, 3, 0)]
    assert width == 2


def test_emoji_sequence_with_zero_width_joiner():
    text = "👩\u200d💻"
    spans, width = split_graphemes(text)
    assert spans == [(0, len(text), 2)]
    assert width == 2


def test_family_emoji_sequence():
    text = "👨\u200d👩\u200d👧\u200d👦"
    spans, width = split_graphemes(text)
    assert spans == [(0, len(text), 2)]
    assert width == 2


def test_multiple_independent_graphemes():
    text = "A界e\u0301"
    assert split_graphemes(text) == (
        [(0, 1, 1), (1, 2, 2), (2, 4, 1)],
        4,
    )


def test_control_characters_have_zero_width():
    spans, width = split_graphemes("\x01A\x7f")
    assert spans == [(0, 1, 0), (1, 2, 1), (2, 3, 1)]
    assert width == 1


def test_consecutive_zero_width_characters_are_attached_to_previous_span():
    text = "A\x01\x02B"
    assert split_graphemes(text) == (
        [(0, 3, 1), (3, 4, 1)],
        2,
    )


def test_all_zero_width_text():
    spans, width = split_graphemes("\u0301\u200d")
    assert spans == [(0, 1, 0), (1, 2, 0)]
    assert width == 0


def test_unicode_version_latest():
    spans, width = split_graphemes("A界", unicode_version="latest")
    assert spans == [(0, 1, 1), (1, 2, 2)]
    assert width == 3


def test_unicode_version_auto():
    spans, width = split_graphemes("A界", unicode_version="auto")
    assert spans == [(0, 1, 1), (1, 2, 2)]
    assert width == 3


def test_explicit_unicode_version():
    spans, width = split_graphemes("A界", unicode_version="15.0.0")
    assert spans == [(0, 1, 1), (1, 2, 2)]
    assert width == 3


def test_invalid_unicode_version_raises_error():
    with pytest.raises((ValueError, TypeError)):
        split_graphemes("A", unicode_version="invalid-version")


def test_none_text_raises_type_error():
    with pytest.raises(TypeError):
        split_graphemes(None)


def test_non_string_text_raises_type_error():
    with pytest.raises(TypeError):
        split_graphemes(123)


def test_non_string_unicode_version_raises_error():
    with pytest.raises((TypeError, AttributeError)):
        split_graphemes("A", unicode_version=15)


def test_spans_cover_all_string_indices_without_gaps():
    text = "A界e\u0301👩\u200d💻"
    spans, _ = split_graphemes(text)

    assert spans[0][0] == 0
    assert spans[-1][1] == len(text)

    for previous, current in zip(spans, spans[1:]):
        assert previous[1] == current[0]


def test_total_width_equals_sum_of_span_widths():
    text = "Hello 界 e\u0301 👩\u200d💻"
    spans, total_width = split_graphemes(text)
    assert total_width == sum(span[2] for span in spans)


def test_each_span_has_valid_start_end_and_width():
    text = "A界e\u0301"
    spans, _ = split_graphemes(text)

    for start, end, width in spans:
        assert isinstance(start, int)
        assert isinstance(end, int)
        assert isinstance(width, int)
        assert 0 <= start < end <= len(text)
        assert width in (0, 1, 2)
