import io

import pytest
from rich.console import Console
from rich.progress import track


def make_console():
    return Console(file=io.StringIO(), width=80, force_terminal=False)


def test_yields_all_values_from_list():
    assert list(track([1, 2, 3], console=make_console())) == [1, 2, 3]


def test_yields_from_range():
    assert list(track(range(5), console=make_console())) == [0, 1, 2, 3, 4]


def test_empty_sequence():
    assert list(track([], console=make_console())) == []


def test_generator_with_total():
    gen = (x * x for x in range(4))
    assert list(track(gen, total=4, console=make_console())) == [0, 1, 4, 9]


def test_generator_without_total():
    gen = (x for x in "abc")
    assert list(track(gen, console=make_console())) == ["a", "b", "c"]


def test_disable():
    assert list(track([1, 2], disable=True, console=make_console())) == [1, 2]


def test_transient():
    assert list(track([1, 2], transient=True, console=make_console())) == [1, 2]


def test_empty_description():
    assert list(track([1, 2], description="", console=make_console())) == [1, 2]


def test_description_written_to_console():
    buf = io.StringIO()
    console = Console(file=buf, width=80, force_terminal=True)
    list(track([1, 2, 3], description="Crunching", console=console, auto_refresh=False))
    assert "Crunching" in buf.getvalue()


def test_returns_lazy_iterable():
    it = track([1, 2, 3], console=make_console())
    assert next(iter(it)) == 1


def test_custom_get_time():
    t = [0.0]

    def fake_time():
        t[0] += 1.0
        return t[0]

    assert list(track([1, 2], get_time=fake_time, console=make_console())) == [1, 2]


def test_refresh_per_second_zero_uses_default():
    assert list(track([1], refresh_per_second=0, console=make_console())) == [1]


def test_non_iterable_raises():
    with pytest.raises(TypeError):
        list(track(42, console=make_console()))
