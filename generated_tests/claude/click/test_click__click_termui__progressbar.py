import io

import pytest

from click.termui import progressbar


def test_iterates_over_length_range():
    out = io.StringIO()
    with progressbar(length=5, file=out) as bar:
        items = list(bar)
    assert items == [0, 1, 2, 3, 4]


def test_iterates_over_iterable():
    out = io.StringIO()
    with progressbar(["a", "b", "c"], file=out) as bar:
        assert list(bar) == ["a", "b", "c"]


def test_length_inferred_from_sized_iterable():
    out = io.StringIO()
    with progressbar([1, 2, 3], file=out) as bar:
        assert bar.length == 3


def test_explicit_length_with_iterable():
    out = io.StringIO()
    with progressbar(iter([1, 2, 3]), length=3, file=out) as bar:
        assert bar.length == 3
        assert list(bar) == [1, 2, 3]


def test_generator_without_length():
    out = io.StringIO()
    with progressbar((x for x in range(3)), file=out) as bar:
        assert list(bar) == [0, 1, 2]


def test_zero_length():
    out = io.StringIO()
    with progressbar(length=0, file=out) as bar:
        assert list(bar) == []


def test_update_advances_position():
    out = io.StringIO()
    with progressbar(length=10, file=out) as bar:
        bar.update(3)
        assert bar.pos == 3
        bar.update(2)
        assert bar.pos == 5


def test_finished_after_full_update():
    out = io.StringIO()
    with progressbar(length=4, file=out) as bar:
        bar.update(4)
        assert bar.finished


def test_label_written_to_non_tty_file():
    out = io.StringIO()
    with progressbar(length=2, label="Working", file=out) as bar:
        for _ in bar:
            pass
    assert "Working" in out.getvalue()


def test_hidden_writes_nothing():
    out = io.StringIO()
    with progressbar(length=3, label="Hidden", hidden=True, file=out) as bar:
        for _ in bar:
            pass
    assert out.getvalue() == ""


def test_custom_chars_and_template_accepted():
    out = io.StringIO()
    with progressbar(
        length=3,
        fill_char="=",
        empty_char=" ",
        bar_template="[%(bar)s] %(info)s",
        width=10,
        show_pos=True,
        show_percent=True,
        show_eta=False,
        info_sep=" | ",
        file=out,
    ) as bar:
        assert list(bar) == [0, 1, 2]


def test_width_zero_accepted():
    out = io.StringIO()
    with progressbar(length=2, width=0, file=out) as bar:
        assert list(bar) == [0, 1]


def test_update_min_steps():
    out = io.StringIO()
    with progressbar(length=10, update_min_steps=5, file=out) as bar:
        assert list(bar) == list(range(10))


def test_iterating_outside_with_block_raises():
    bar = progressbar(length=3, file=io.StringIO())
    with pytest.raises(RuntimeError):
        list(bar)


def test_missing_iterable_and_length_raises_type_error():
    with pytest.raises(TypeError):
        progressbar(file=io.StringIO())


def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        progressbar(length=3, not_a_real_option=True)
