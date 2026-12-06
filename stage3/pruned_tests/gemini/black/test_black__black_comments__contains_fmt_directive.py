import pytest
from black.comments import contains_fmt_directive
from black.comments import FMT_OFF, FMT_ON, FMT_SKIP


def test_contains_fmt_directive_single_fmt_off():
    assert contains_fmt_directive("# fmt: off") is True














def test_contains_fmt_directive_custom_directives_subset():
    assert contains_fmt_directive("# fmt: off", directives=FMT_ON) is False
    assert contains_fmt_directive("# fmt: on", directives=FMT_ON) is True


def test_contains_fmt_directive_yapf_default():
    assert contains_fmt_directive("# yapf: disable") is True
    assert contains_fmt_directive("# fmt: skip", directives=FMT_OFF | FMT_SKIP) is True


def test_contains_fmt_directive_invalid_input():
    with pytest.raises(AttributeError):
        contains_fmt_directive(None)  # type: ignore[arg-type]
