import re

import pytest

import rich._timer as timer_module
from rich._timer import timer


def test_prints_default_subject(capsys):
    with timer():
        pass
    out = capsys.readouterr().out
    assert re.fullmatch(r"time elapsed \d+\.\dms\n", out)


def test_prints_custom_subject(capsys):
    with timer("loading"):
        pass
    assert capsys.readouterr().out.startswith("loading elapsed ")


def test_elapsed_time_is_computed(capsys, monkeypatch):
    times = iter([10.0, 10.5])
    monkeypatch.setattr(timer_module, "time", lambda: next(times))
    with timer("work"):
        pass
    assert capsys.readouterr().out == "work elapsed 500.0ms\n"


def test_zero_elapsed_time(capsys, monkeypatch):
    monkeypatch.setattr(timer_module, "time", lambda: 5.0)
    with timer():
        pass
    assert capsys.readouterr().out == "time elapsed 0.0ms\n"


def test_elapsed_is_rounded_to_one_decimal(capsys, monkeypatch):
    times = iter([0.0, 0.00123456])
    monkeypatch.setattr(timer_module, "time", lambda: next(times))
    with timer():
        pass
    assert capsys.readouterr().out == "time elapsed 1.2ms\n"


def test_body_runs_and_yields_none(capsys):
    executed = []
    with timer() as value:
        executed.append(True)
    assert executed == [True]
    assert value is None


def test_nothing_printed_before_block_exits(capsys):
    with timer():
        assert capsys.readouterr().out == ""


def test_empty_subject(capsys):
    with timer(""):
        pass
    assert capsys.readouterr().out.startswith(" elapsed ")


def test_non_string_subject_is_formatted(capsys):
    with timer(123):
        pass
    assert capsys.readouterr().out.startswith("123 elapsed ")


def test_exception_propagates_and_nothing_printed(capsys):
    with pytest.raises(ValueError):
        with timer("fail"):
            raise ValueError("boom")
    assert capsys.readouterr().out == ""
