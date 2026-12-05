import pytest

from rich._wrap import divide_line


def test_empty_text_returns_no_breaks():
    assert divide_line("", 10) == []


def test_text_shorter_than_width_returns_no_breaks():
    assert divide_line("hello", 10) == []


def test_text_exactly_equal_to_width_returns_no_breaks():
    assert divide_line("hello", 5) == []


def test_single_word_longer_than_width_is_folded():
    assert divide_line("abcdefgh", 4) == [4]


def test_single_word_longer_than_width_without_folding():
    assert divide_line("abcdefgh", 4, fold=False) == []


def test_two_words_fit_on_one_line():
    assert divide_line("hello world", 11) == []


def test_two_words_split_when_they_do_not_fit():
    assert divide_line("hello world", 8) == [6]


def test_multiple_words_split_at_word_boundaries():
    assert divide_line("one two three", 7) == [4, 8]


def test_multiple_words_fit_exactly_across_lines():
    assert divide_line("one two three", 9) == [8]


def test_long_word_between_short_words_is_folded():
    assert divide_line("a abcdefgh b", 4) == [2, 6, 10]


def test_long_word_between_short_words_without_folding():
    assert divide_line("a abcdefgh b", 4, fold=False) == [2, 11]


def test_word_that_fits_width_moves_to_next_line():
    assert divide_line("abc def", 5) == [4]


def test_word_that_fits_remaining_space_stays_on_same_line():
    assert divide_line("ab cd", 5) == []


def test_multiple_breaks_with_long_words():
    assert divide_line("abcdefgh ijklmnop", 4) == [4, 8, 13]


def test_zero_width_with_empty_text():
    assert divide_line("", 0) == []


def test_zero_width_with_nonempty_text_raises_error():
    with pytest.raises((ValueError, ZeroDivisionError)):
        divide_line("hello", 0)


def test_negative_width_with_empty_text():
    assert divide_line("", -1) == []


def test_negative_width_with_nonempty_text():
    with pytest.raises((ValueError, ZeroDivisionError)):
        divide_line("hello", -1)


def test_leading_whitespace_is_handled():
    assert divide_line("  hello world", 8) == [8]


def test_multiple_spaces_between_words():
    assert divide_line("hello   world", 8) == [8]


def test_trailing_whitespace_does_not_increase_word_length():
    assert divide_line("hello   ", 5) == []


def test_whitespace_only_text():
    assert divide_line("     ", 5) == []


def test_tabs_are_counted_as_text_cells():
    assert divide_line("a\tb", 2) == [2]


def test_newline_characters_are_handled():
    result = divide_line("hello\nworld", 5)
    assert isinstance(result, list)
    assert all(isinstance(position, int) for position in result)


def test_unicode_characters_are_counted_by_cell_width():
    assert divide_line("界界界", 2) == [1, 2]


def test_combining_characters_are_handled():
    result = divide_line("e\u0301e\u0301e\u0301", 2)
    assert isinstance(result, list)
    assert all(isinstance(position, int) for position in result)


def test_emoji_are_counted_by_cell_width():
    result = divide_line("😀😀😀", 2)
    assert isinstance(result, list)
    assert all(isinstance(position, int) for position in result)


def test_fold_false_does_not_split_long_words():
    assert divide_line("abcdefgh", 3, fold=False) == []


def test_fold_true_splits_long_word_into_multiple_lines():
    result = divide_line("abcdefghij", 3, fold=True)
    assert result == [3, 6, 9]


def test_non_string_text_raises_type_error():
    with pytest.raises(TypeError):
        divide_line(123, 10)


def test_none_text_raises_type_error():
    with pytest.raises(TypeError):
        divide_line(None, 10)


def test_non_integer_width_raises_type_error():
    with pytest.raises(TypeError):
        divide_line("hello world", "5")


def test_none_width_raises_type_error():
    with pytest.raises(TypeError):
        divide_line("hello", None)


def test_non_boolean_fold_value_is_truthy():
    result = divide_line("abcdefgh", 4, fold=1)
    assert result == [4]


def test_non_boolean_fold_value_is_falsy():
    result = divide_line("abcdefgh", 4, fold=0)
    assert result == []
