import io

import pytest

from rich import get_console, reconfigure


@pytest.fixture(autouse=True)
def restore_global_console():
    console = get_console()
    saved = console.__dict__.copy()
    yield
    console.__dict__ = saved


def test_changes_width_of_global_console():
    reconfigure(width=55)
    assert get_console().width == 55


def test_keeps_same_console_object():
    before = get_console()
    reconfigure(width=40)
    assert get_console() is before


def test_redirects_output_to_file():
    buffer = io.StringIO()
    reconfigure(file=buffer)
    get_console().print("hello")
    assert buffer.getvalue() == "hello\n"


def test_rich_print_uses_reconfigured_console():
    from rich import print as rich_print

    buffer = io.StringIO()
    reconfigure(file=buffer)
    rich_print("via rich")
    assert buffer.getvalue() == "via rich\n"


def test_multiple_reconfigurations_last_wins():
    reconfigure(width=30)
    reconfigure(width=70)
    assert get_console().width == 70


def test_no_arguments_resets_to_default_console():
    reconfigure(width=33)
    reconfigure()
    from rich.console import Console

    assert get_console().width == Console().width


def test_returns_none():
    assert reconfigure(width=60) is None


def test_invalid_keyword_raises_type_error():
    with pytest.raises(TypeError):
        reconfigure(not_a_real_option=True)


def test_invalid_keyword_leaves_console_unchanged():
    reconfigure(width=44)
    with pytest.raises(TypeError):
        reconfigure(bogus=1)
    assert get_console().width == 44
