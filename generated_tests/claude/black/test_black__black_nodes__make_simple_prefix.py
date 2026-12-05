import pytest

from black.nodes import make_simple_prefix


def test_no_form_feed_newlines():
    assert make_simple_prefix(3, False) == "\n\n\n"


def test_zero_newlines():
    assert make_simple_prefix(0, False) == ""


def test_one_newline():
    assert make_simple_prefix(1, False) == "\n"


def test_form_feed_one_newline():
    assert make_simple_prefix(1, True) == "\f\n"


def test_form_feed_multiple_newlines():
    assert make_simple_prefix(3, True) == "\n\n\f\n"


def test_form_feed_zero_newlines():
    # nl_count - 1 is negative -> empty repetition
    assert make_simple_prefix(0, True) == "\f\n"


def test_custom_empty_line_without_form_feed():
    assert make_simple_prefix(2, False, empty_line="\r\n") == "\r\n\r\n"


def test_custom_empty_line_with_form_feed():
    assert make_simple_prefix(2, True, empty_line="\r\n") == "\r\n\f\r\n"


def test_empty_string_empty_line():
    assert make_simple_prefix(5, False, empty_line="") == ""
    assert make_simple_prefix(5, True, empty_line="") == "\f"


def test_negative_count_without_form_feed():
    assert make_simple_prefix(-2, False) == ""


def test_truthy_non_bool_form_feed():
    assert make_simple_prefix(2, 1) == "\n\f\n"


def test_non_int_count_raises_type_error():
    with pytest.raises(TypeError):
        make_simple_prefix(1.5, False)


def test_none_count_raises_type_error():
    with pytest.raises(TypeError):
        make_simple_prefix(None, False)


def test_missing_arguments_raise():
    with pytest.raises(TypeError):
        make_simple_prefix(1)
