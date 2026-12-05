import pytest
from click.formatting import join_options


def test_single_long_option():
    assert join_options(["--help"]) == ("--help", False)


def test_single_short_option():
    assert join_options(["-h"]) == ("-h", False)


def test_short_sorted_before_long():
    assert join_options(["--verbose", "-v"]) == ("-v, --verbose", False)


def test_already_sorted_order_kept():
    assert join_options(["-v", "--verbose"]) == ("-v, --verbose", False)


def test_slash_prefix_detected():
    result, slash = join_options(["/debug"])
    assert result == "/debug"
    assert slash is True


def test_mixed_slash_and_dash():
    result, slash = join_options(["--debug", "/debug"])
    assert slash is True
    assert result == "/debug, --debug"


def test_empty_iterable():
    assert join_options([]) == ("", False)


def test_stable_sort_same_prefix_length():
    assert join_options(["--b", "--a"]) == ("--b, --a", False)


def test_accepts_generator():
    gen = (o for o in ["--x", "-x"])
    assert join_options(gen) == ("-x, --x", False)


def test_option_without_prefix():
    result, slash = join_options(["name", "-n"])
    assert result == "name, -n"
    assert slash is False


def test_plus_prefix_not_slash():
    result, slash = join_options(["+w", "--wide"])
    assert slash is False
    assert result == "+w, --wide"


def test_double_slash_prefix_is_not_single_slash():
    result, slash = join_options(["//x"])
    assert slash is False
    assert result == "//x"


def test_returns_tuple():
    rv = join_options(["-a"])
    assert isinstance(rv, tuple)
    assert len(rv) == 2


def test_none_raises():
    with pytest.raises(TypeError):
        join_options(None)


def test_non_string_items_raise():
    with pytest.raises((TypeError, AttributeError)):
        join_options([1, 2])
