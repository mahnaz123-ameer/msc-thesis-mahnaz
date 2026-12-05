import pytest
from click.core import Command, Option
from click.decorators import option


def test_option_basic():
    @option("--count", default=1, help="Number of greetings.")
    def dummy():
        pass

    assert hasattr(dummy, "__click_params__")
    assert len(dummy.__click_params__) == 1

    param = dummy.__click_params__[0]
    assert isinstance(param, Option)
    assert param.opts == ["--count"]
    assert param.default == 1
    assert param.help == "Number of greetings."


def test_option_multiple_param_decls():
    @option("-n", "--name", default="World")
    def dummy():
        pass

    param = dummy.__click_params__[0]
    assert param.opts == ["-n", "--name"]


def test_option_custom_cls():
    class CustomOption(Option):
        pass

    @option("--custom", cls=CustomOption)
    def dummy():
        pass

    param = dummy.__click_params__[0]
    assert isinstance(param, CustomOption)


def test_option_multiple_decorators():
    @option("--foo", default="bar")
    @option("--baz", is_flag=True)
    def dummy():
        pass

    assert len(dummy.__click_params__) == 2
    # Click decorators append params in reverse order of decoration (outer first)
    assert dummy.__click_params__[0].opts == ["--foo"]
    assert dummy.__click_params__[1].opts == ["--baz"]


def test_option_integration_with_command():
    @option("--name", default="Friend")
    def dummy():
        pass

    cmd = Command("dummy", callback=dummy, params=dummy.__click_params__)
    assert len(cmd.params) == 1
    assert cmd.params[0].opts == ["--name"]


def test_option_invalid_attrs():
    # Passing invalid attributes for the default Option class should raise TypeError
    with pytest.raises(TypeError):
        @option("--invalid", non_existent_attribute=True)
        def dummy():
            pass
