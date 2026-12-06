from typing import Iterable
from functools import wraps
from rich.console import group
from rich.console import Group


def test_group_decorator_default_fit():
    @group()
    def my_renderables() -> Iterable[str]:
        return ["line 1", "line 2"]

    result = my_renderables()
    assert isinstance(result, Group)
    # Check that the underlying renderables are stored in the group
    assert list(result.renderables) == ["line 1", "line 2"]
    # Check default fit value (True)
    assert result.fit is True


def test_group_decorator_explicit_fit_false():
    @group(fit=False)
    def my_renderables() -> Iterable[str]:
        return ["content"]

    result = my_renderables()
    assert isinstance(result, Group)
    assert list(result.renderables) == ["content"]
    assert result.fit is False


def test_group_decorator_with_arguments():
    @group(fit=True)
    def add_prefix(prefix: str, count: int) -> Iterable[str]:
        return [f"{prefix}-{i}" for i in range(count)]

    result = add_prefix("item", 3)
    assert isinstance(result, Group)
    assert list(result.renderables) == ["item-0", "item-1", "item-2"]


def test_group_decorator_empty_iterable():
    @group()
    def empty_renderables() -> Iterable[str]:
        return []

    result = empty_renderables()
    assert isinstance(result, Group)
    assert list(result.renderables) == []


def test_group_decorator_preserves_metadata():
    @group()
    def documented_method() -> Iterable[str]:
        """This is a docstring."""
        return ["a"]

    assert documented_method.__name__ == "documented_method"
    assert documented_method.__doc__ == "This is a docstring."
