import pytest

from black.ranges import parse_line_ranges


FORMAT_MSG = "Incorrect --line-ranges format, expect 'START-END', found"
INTEGER_MSG = "Incorrect --line-ranges value, expect integer ranges, found"
POSITIVE_MSG = "Incorrect --line-ranges value, expect positive integers, found"
ORDER_MSG = "Incorrect --line-ranges value, expect START <= END, found"


# ---------- Normal cases ----------

def test_single_range():
    assert parse_line_ranges(["1-5"]) == [(1, 5)]






def test_order_is_preserved():
    assert parse_line_ranges(["10-20", "1-2", "5-6"]) == [(10, 20), (1, 2), (5, 6)]








def test_empty_sequence_returns_empty_list():
    assert parse_line_ranges([]) == []


def test_tuple_input():
    assert parse_line_ranges(("1-2", "3-4")) == [(1, 2), (3, 4)]


def test_returns_list_of_int_tuples():
    result = parse_line_ranges(["1-2"])
    assert isinstance(result, list)
    assert isinstance(result[0], tuple)
    assert all(type(n) is int for n in result[0])


def test_input_not_modified():
    ranges = ["1-2", "3-4"]
    parse_line_ranges(ranges)
    assert ranges == ["1-2", "3-4"]


# ---------- Lenient int() parsing ----------







def test_underscores_in_numbers_are_accepted():
    assert parse_line_ranges(["1_000-2_000"]) == [(1000, 2000)]


# ---------- Format errors ----------

@pytest.mark.parametrize("value", ["5",    ])
def test_missing_dash_raises_format_error(value):
    with pytest.raises(ValueError) as info:
        parse_line_ranges([value])
    assert str(info.value) == f"{FORMAT_MSG} {value!r}"


@pytest.mark.parametrize("value", ["1-2-3",    ])
def test_too_many_dashes_raises_format_error(value):
    with pytest.raises(ValueError, match="expect 'START-END'"):
        parse_line_ranges([value])


# ---------- Integer errors ----------

@pytest.mark.parametrize("value", [ "1-b", "a-1",      ])
def test_non_integer_parts_raise_integer_error(value):
    with pytest.raises(ValueError) as info:
        parse_line_ranges([value])
    assert str(info.value) == f"{INTEGER_MSG} {value!r}"


def test_integer_error_has_no_chained_cause():
    with pytest.raises(ValueError) as info:
        parse_line_ranges(["a-b"])
    assert info.value.__cause__ is None


# ---------- Positive integer errors ----------

@pytest.mark.parametrize("value", ["0-5",  "1-0"])
def test_zero_raises_positive_error(value):
    with pytest.raises(ValueError) as info:
        parse_line_ranges([value])
    assert str(info.value) == f"{POSITIVE_MSG} {value!r}"


def test_zero_end_reports_positive_error_not_order_error():
    with pytest.raises(ValueError, match="positive integers"):
        parse_line_ranges(["5-0"])


# ---------- Order errors ----------

def test_start_greater_than_end_raises():
    with pytest.raises(ValueError) as info:
        parse_line_ranges(["5-1"])
    assert str(info.value) == f"{ORDER_MSG} '5-1'"


def test_start_one_greater_than_end_raises():
    with pytest.raises(ValueError, match="START <= END"):
        parse_line_ranges(["3-2"])


# ---------- Errors with multiple ranges ----------

def test_first_invalid_range_reported():
    with pytest.raises(ValueError) as info:
        parse_line_ranges(["1-2", "x-y", "5-1"])
    assert "'x-y'" in str(info.value)


def test_invalid_range_after_valid_ones_raises():
    with pytest.raises(ValueError, match="START <= END"):
        parse_line_ranges(["1-2", "3-4", "9-8"])


# ---------- Invalid input types ----------

def test_none_raises_type_error():
    with pytest.raises(TypeError):
        parse_line_ranges(None)


def test_non_string_item_raises():
    with pytest.raises((AttributeError, TypeError)):
        parse_line_ranges([5])


def test_tuple_item_raises():
    with pytest.raises((AttributeError, TypeError)):
        parse_line_ranges([(1, 2)])


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        parse_line_ranges()


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "ranges, expected",
    [
        (["1-1"], [(1, 1)]),
        
        
        (["100-200", "1-1"], [(100, 200), (1, 1)]),
    ],
)
def test_valid_table(ranges, expected):
    assert parse_line_ranges(ranges) == expected


@pytest.mark.parametrize(
    "value, message",
    [
        ("1", "expect 'START-END'"),
        
        
        ("0-2", "expect positive integers"),
        
    ],
)
def test_invalid_table(value, message):
    with pytest.raises(ValueError, match=message):
        parse_line_ranges([value])
