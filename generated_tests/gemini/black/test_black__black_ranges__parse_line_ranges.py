import pytest

from black.ranges import parse_line_ranges


def test_parse_line_ranges_single_and_multiple_ranges():
    assert parse_line_ranges(["1-10"]) == [(1, 10)]
    assert parse_line_ranges(["1-5", "10-20", "100-150"]) == [
        (1, 5),
        (10, 20),
        (100, 150),
    ]


def test_parse_line_ranges_equal_start_and_end_edge_case():
    assert parse_line_ranges(["1-1", "42-42"]) == [(1, 1), (42, 42)]


def test_parse_line_ranges_empty_sequence():
    assert parse_line_ranges([]) == []
    assert parse_line_ranges(()) == []


def test_parse_line_ranges_invalid_format_raises_value_error():
    with pytest.raises(ValueError, match="expect 'START-END'"):
        parse_line_ranges(["10"])

    with pytest.raises(ValueError, match="expect 'START-END'"):
        parse_line_ranges(["1-2-3"])

    with pytest.raises(ValueError, match="expect 'START-END'"):
        parse_line_ranges([""])


def test_parse_line_ranges_non_integer_values_raise_value_error():
    with pytest.raises(ValueError, match="expect integer ranges"):
        parse_line_ranges(["a-b"])

    with pytest.raises(ValueError, match="expect integer ranges"):
        parse_line_ranges(["1-five"])

    with pytest.raises(ValueError, match="expect integer ranges"):
        parse_line_ranges(["1.5-3.5"])


def test_parse_line_ranges_non_positive_integers_raise_value_error():
    with pytest.raises(ValueError, match="expect positive integers"):
        parse_line_ranges(["0-5"])

    with pytest.raises(ValueError, match="expect positive integers"):
        parse_line_ranges(["1-0"])

    with pytest.raises(ValueError, match="expect integer ranges"):
        parse_line_ranges(["-2-5"])


def test_parse_line_ranges_start_greater_than_end_raises_value_error():
    with pytest.raises(ValueError, match="expect START <= END"):
        parse_line_ranges(["10-5"])

    with pytest.raises(ValueError, match="expect START <= END"):
        parse_line_ranges(["2-1"])


def test_parse_line_ranges_invalid_input_types_raise_expected_exceptions():
    with pytest.raises(TypeError):
        parse_line_ranges(None)  # type: ignore[arg-type]

    with pytest.raises(AttributeError):
        parse_line_ranges([123])  # type: ignore[list-item]
