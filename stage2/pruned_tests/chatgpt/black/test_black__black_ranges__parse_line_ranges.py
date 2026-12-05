import pytest

from black.ranges import parse_line_ranges


def test_parse_single_line_range():
    assert parse_line_ranges(["1-5"]) == [(1, 5)]


def test_parse_multiple_line_ranges():
    assert parse_line_ranges(["1-5", "10-20", "25-30"]) == [
        (1, 5),
        (10, 20),
        (25, 30),
    ]


def test_parse_single_line_range_with_same_start_and_end():
    assert parse_line_ranges(["5-5"]) == [(5, 5)]


def test_parse_range_starting_at_line_one():
    assert parse_line_ranges(["1-10"]) == [(1, 10)]


def test_parse_range_with_large_line_numbers():
    assert parse_line_ranges(["1000-2000"]) == [(1000, 2000)]


def test_parse_range_with_zero_padding():
    assert parse_line_ranges(["01-05"]) == [(1, 5)]


def test_parse_empty_sequence():
    assert parse_line_ranges([]) == []


def test_parse_multiple_identical_ranges():
    assert parse_line_ranges(["1-5", "1-5"]) == [(1, 5), (1, 5)]


def test_parse_unsorted_ranges_preserves_order():
    assert parse_line_ranges(["10-20", "1-5", "6-9"]) == [
        (10, 20),
        (1, 5),
        (6, 9),
    ]


def test_parse_adjacent_ranges():
    assert parse_line_ranges(["1-5", "6-10"]) == [(1, 5), (6, 10)]


def test_parse_ranges_with_whitespace():
    assert parse_line_ranges([" 1-5 ", "10 - 20"]) == [(1, 5), (10, 20)]


def test_invalid_range_without_separator_raises_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges format"):
        parse_line_ranges(["1"])


def test_invalid_range_with_multiple_separators_raises_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges format"):
        parse_line_ranges(["1-5-10"])


def test_invalid_empty_string_raises_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges format"):
        parse_line_ranges([""])


def test_invalid_non_integer_start_raises_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges value"):
        parse_line_ranges(["abc-5"])


def test_invalid_non_integer_end_raises_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges value"):
        parse_line_ranges(["1-abc"])


def test_invalid_float_values_raise_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges value"):
        parse_line_ranges(["1.5-5.5"])


def test_invalid_negative_start_raises_value_error():
    with pytest.raises(ValueError, match="positive integers"):
        parse_line_ranges(["-1-5"])


def test_invalid_zero_start_raises_value_error():
    with pytest.raises(ValueError, match="positive integers"):
        parse_line_ranges(["0-5"])


def test_invalid_zero_end_raises_value_error():
    with pytest.raises(ValueError, match="positive integers"):
        parse_line_ranges(["1-0"])


def test_invalid_negative_end_raises_value_error():
    with pytest.raises(ValueError, match="positive integers"):
        parse_line_ranges(["1--5"])


def test_invalid_start_greater_than_end_raises_value_error():
    with pytest.raises(ValueError, match="START <= END"):
        parse_line_ranges(["10-5"])


def test_invalid_equal_negative_values_raise_value_error():
    with pytest.raises(ValueError, match="positive integers"):
        parse_line_ranges(["-5--5"])


def test_invalid_range_with_only_separator_raises_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges value"):
        parse_line_ranges(["-"])


def test_invalid_range_with_extra_text_raises_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges value"):
        parse_line_ranges(["start-5"])


def test_invalid_range_with_trailing_separator_raises_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges value"):
        parse_line_ranges(["5-"])


def test_invalid_range_with_leading_separator_raises_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges value"):
        parse_line_ranges(["-5"])


def test_invalid_range_in_multiple_ranges_raises_value_error():
    with pytest.raises(ValueError, match="Incorrect --line-ranges value"):
        parse_line_ranges(["1-5", "abc-10", "15-20"])


def test_error_message_contains_invalid_range():
    invalid_range = "abc-10"

    with pytest.raises(ValueError) as exc_info:
        parse_line_ranges([invalid_range])

    assert invalid_range in str(exc_info.value)


def test_format_error_message_contains_invalid_range():
    invalid_range = "1-5-10"

    with pytest.raises(ValueError) as exc_info:
        parse_line_ranges([invalid_range])

    assert invalid_range in str(exc_info.value)


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        parse_line_ranges(None)


def test_integer_input_raises_type_error():
    with pytest.raises(TypeError):
        parse_line_ranges(123)


def test_non_string_element_raises_attribute_error():
    with pytest.raises(AttributeError):
        parse_line_ranges([123])


def test_none_element_raises_attribute_error():
    with pytest.raises(AttributeError):
        parse_line_ranges([None])


def test_tuple_input_is_supported():
    assert parse_line_ranges(("1-5", "10-15")) == [(1, 5), (10, 15)]


def test_generator_input_is_supported():
    ranges = (item for item in ["1-5", "10-15"])

    assert parse_line_ranges(ranges) == [(1, 5), (10, 15)]


def test_returns_list_of_tuples():
    result = parse_line_ranges(["1-5", "10-20"])

    assert isinstance(result, list)
    assert all(isinstance(item, tuple) for item in result)
    assert all(len(item) == 2 for item in result)


def test_returns_integer_values():
    result = parse_line_ranges(["1-5", "10-20"])

    assert all(
        isinstance(value, int)
        for line_range in result
        for value in line_range
    )
