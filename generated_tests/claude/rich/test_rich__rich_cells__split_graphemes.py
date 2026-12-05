import pytest

from rich.cells import split_graphemes


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch):
    monkeypatch.delenv("UNICODE_VERSION", raising=False)


def test_empty_string():
    assert split_graphemes("") == ([], 0)


def test_ascii_text():
    assert split_graphemes("abc") == ([(0, 1, 1), (1, 2, 1), (2, 3, 1)], 3)


def test_wide_characters():
    assert split_graphemes("你好") == ([(0, 1, 2), (1, 2, 2)], 4)


def test_mixed_width_text():
    assert split_graphemes("a中b") == ([(0, 1, 1), (1, 2, 2), (2, 3, 1)], 4)


def test_combining_mark_joins_previous_character():
    assert split_graphemes("e\u0301x") == ([(0, 2, 1), (2, 3, 1)], 2)


def test_multiple_combining_marks():
    assert split_graphemes("e\u0301\u0308") == ([(0, 3, 1)], 1)


def test_leading_combining_mark():
    assert split_graphemes("\u0301a") == ([(0, 1, 0), (1, 2, 1)], 1)


def test_control_character_alone():
    assert split_graphemes("\n") == ([(0, 1, 0)], 0)


def test_control_character_joins_previous_span():
    assert split_graphemes("a\n") == ([(0, 2, 1)], 1)


def test_zero_width_joiner_combines_emoji():
    assert split_graphemes("👨\u200d👩") == ([(0, 3, 2)], 2)


def test_multiple_zero_width_joiners_in_emoji_sequence():
    assert split_graphemes("👨\u200d👩\u200d👧") == ([(0, 5, 2)], 2)


def test_zero_width_joiner_consumes_following_character():
    assert split_graphemes("a\u200db") == ([(0, 3, 1)], 1)


def test_trailing_zero_width_joiner():
    assert split_graphemes("a\u200d") == ([(0, 2, 1)], 1)


def test_lone_zero_width_joiner():
    assert split_graphemes("\u200d") == ([(0, 1, 0)], 0)


def test_two_zero_width_joiners():
    assert split_graphemes("\u200d\u200d") == ([(0, 2, 0)], 0)


def test_leading_zero_width_joiner_does_not_consume_next_character():
    assert split_graphemes("\u200da") == ([(0, 1, 0), (1, 2, 1)], 1)


def test_variation_selector_widens_narrow_character():
    assert split_graphemes("\u2764\ufe0f") == ([(0, 2, 2)], 2)


def test_variation_selector_does_not_widen_letter():
    assert split_graphemes("a\ufe0f") == ([(0, 2, 1)], 1)


def test_variation_selector_does_not_widen_wide_character():
    assert split_graphemes("中\ufe0f") == ([(0, 2, 2)], 2)


def test_repeated_variation_selector_widens_only_once():
    assert split_graphemes("\u2764\ufe0f\ufe0f") == ([(0, 3, 2)], 2)


def test_lone_variation_selector():
    assert split_graphemes("\ufe0f") == ([(0, 1, 0)], 0)


def test_leading_variation_selector():
    assert split_graphemes("\ufe0fa") == ([(0, 1, 0), (1, 2, 1)], 1)


def test_variation_selector_after_unmeasured_character():
    assert split_graphemes("\n\ufe0f") == ([(0, 2, 0)], 0)


def test_spans_cover_string_without_gaps():
    text = "\u0301ab中e\u0301👨\u200d👩\u2764\ufe0f\n"
    spans, width = split_graphemes(text)
    assert spans[0][0] == 0
    assert spans[-1][1] == len(text)
    assert all(left[1] == right[0] for left, right in zip(spans, spans[1:]))
    assert width == sum(span[2] for span in spans)


def test_latest_unicode_version():
    assert split_graphemes("a中", "latest") == ([(0, 1, 1), (1, 2, 2)], 3)


def test_explicit_unicode_version():
    assert split_graphemes("a中", "9.0.0") == ([(0, 1, 1), (1, 2, 2)], 3)


def test_invalid_unicode_version_falls_back_to_latest():
    assert split_graphemes("a中", "invalid") == split_graphemes("a中", "latest")


def test_none_text_raises_type_error():
    with pytest.raises(TypeError):
        split_graphemes(None)


def test_integer_text_raises_type_error():
    with pytest.raises(TypeError):
        split_graphemes(123)


def test_bytes_text_raises_type_error():
    with pytest.raises(TypeError):
        split_graphemes(b"abc")


def test_none_unicode_version_raises_error():
    with pytest.raises((AttributeError, TypeError)):
        split_graphemes("a", None)
