import pytest
from black.nodes import make_simple_prefix


def test_make_simple_prefix_normal():
    # Standard newlines, no form feed
    assert make_simple_prefix(0, False) == ""
    assert make_simple_prefix(1, False) == "\n"
    assert make_simple_prefix(3, False) == "\n\n\n"


def test_make_simple_prefix_custom_empty_line():
    # Custom empty line string
    assert make_simple_prefix(2, False, empty_line="\r\n") == "\r\n\r\n"
    assert make_simple_prefix(1, True, empty_line="<br>") == "\f<br>"


def test_make_simple_prefix_form_feed():
    # Form feed present with various newline counts
    # Formula: (empty_line * (nl_count - 1)) + "\f" + empty_line
    assert make_simple_prefix(1, True) == "\f\n"
    assert make_simple_prefix(2, True) == "\n\f\n"
    assert make_simple_prefix(4, True) == "\n\n\n\f\n"


def test_make_simple_prefix_edge_cases():
    # Edge case: nl_count = 0 with form feed (results in -1 multiplication, then \f + empty_line)
    # empty_line * (-1) evaluates to "" in Python for strings
    assert make_simple_prefix(0, True) == "\f\n"

    # Negative counts (Python string multiplication with negative numbers yields "")
    assert make_simple_prefix(-1, False) == ""
    assert make_simple_prefix(-2, True) == "\f\n"
