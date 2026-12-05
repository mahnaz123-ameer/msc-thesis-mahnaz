import io

import pytest

from rich.console import Console, Group, group


def render(renderable):
    buffer = io.StringIO()
    Console(file=buffer, width=40).print(renderable)
    return buffer.getvalue()


def test_decorated_function_returns_group():
    @group()
    def make():
        yield "a"
        yield "b"

    assert isinstance(make(), Group)


def test_group_contains_renderables():
    @group()
    def make():
        yield "first"
        yield "second"

    assert list(make().renderables) == ["first", "second"]


def test_accepts_list_return_value():
    @group()
    def make():
        return ["x", "y", "z"]

    assert list(make().renderables) == ["x", "y", "z"]


def test_fit_defaults_to_true():
    @group()
    def make():
        yield "a"

    assert make().fit is True


def test_fit_false_is_passed():
    @group(fit=False)
    def make():
        yield "a"

    assert make().fit is False


def test_arguments_forwarded():
    @group()
    def make(prefix, count=2):
        for i in range(count):
            yield f"{prefix}{i}"

    assert list(make("item", count=3).renderables) == ["item0", "item1", "item2"]


def test_preserves_metadata():
    @group()
    def documented():
        """Docstring here."""
        yield "a"

    assert documented.__name__ == "documented"
    assert documented.__doc__ == "Docstring here."


def test_works_on_methods():
    class Thing:
        @group()
        def render(self):
            yield "from method"

    assert list(Thing().render().renderables) == ["from method"]


def test_empty_iterable_gives_empty_group():
    @group()
    def make():
        return []

    assert list(make().renderables) == []


def test_rendering_output():
    @group()
    def make():
        yield "line one"
        yield "line two"

    assert render(make()) == "line one\nline two\n"


def test_non_iterable_return_raises_type_error():
    @group()
    def make():
        return 42

    with pytest.raises(TypeError):
        make()


def test_using_without_parentheses_is_misuse():
    @group
    def make():
        yield "a"

    with pytest.raises(TypeError):
        make()
