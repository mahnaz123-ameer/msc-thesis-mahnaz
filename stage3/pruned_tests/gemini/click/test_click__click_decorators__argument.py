import pytest
from click.decorators import argument
from click.core import Argument, Command


def test_argument_decorator_basic():
    """Test that the argument decorator attaches a standard Argument to a function."""
    @argument("foo")
    def dummy():
        pass

    assert hasattr(dummy, "__click_params__")
    params = dummy.__click_params__
    assert len(params) == 1
    assert isinstance(params[0], Argument)
    assert params[0].name == "foo"
    assert params[0].opts == []


def test_argument_decorator_multiple_decls():
    """Test argument decorator with multiple declarations."""
    @argument("foo", "bar")
    def dummy():
        pass

    params = dummy.__click_params__
    assert len(params) == 1
    assert isinstance(params[0], Argument)
    assert params[0].name == "foo"


def test_argument_decorator_with_attrs():
    """Test argument decorator passing keyword attributes like required, type, etc."""
    @argument("count", type=int, required=False, default=1)
    def dummy():
        pass

    params = dummy.__click_params__
    assert len(params) == 1
    arg = params[0]
    assert arg.name == "count"
    assert arg.type == int
    assert arg.required is False
    assert arg.default == 1


def test_argument_decorator_custom_class():
    """Test argument decorator with a custom argument class."""
    class CustomArgument(Argument):
        def __init__(self, *args, **kwargs):
            kwargs.setdefault("default", 42)
            super().__init__(*args, **kwargs)

    @argument("custom", cls=CustomArgument)
    def dummy():
        pass

    params = dummy.__click_params__
    assert len(params) == 1
    arg = params[0]
    assert isinstance(arg, CustomArgument)
    assert arg.name == "custom"
    assert arg.default == 42


def test_argument_decorator_multiple_decorators():
    """Test stacking multiple argument decorators on a single function."""
    @argument("arg1")
    @argument("arg2", type=float)
    def dummy():
        pass

    params = dummy.__click_params__
    # Decorators wrap from bottom to top, so arg2 is added first, then arg1.
    # Depending on _param_memo implementation order, let's verify both are present.
    assert len(params) == 2
    names = {p.name for p in params}
    assert names == {"arg1", "arg2"}


def test_argument_integration_with_command():
    """Test that parameters attached via argument decorator are recognized by Command."""
    @argument("name", required=True)
    def dummy_cmd():
        pass

    # Wrap the decorated function in a Command to verify integration
    cmd = Command("dummy", callback=dummy_cmd)
    assert len(cmd.params) == 1
    assert cmd.params[0].name == "name"
    assert cmd.params[0].required is True
