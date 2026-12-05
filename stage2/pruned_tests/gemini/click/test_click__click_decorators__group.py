import pytest
from click.decorators import group


def test_group_without_parens():
    @group
    def cli():
        pass

    assert cli.name == "cli"
    assert hasattr(cli, "commands")


def test_group_with_empty_parens():
    @group()
    def cli():
        pass

    assert cli.name == "cli"


def test_group_with_custom_name_and_help():
    @group("custom", help="Custom help")
    def cli():
        pass

    assert cli.name == "custom"
    assert cli.help == "Custom help"


def test_group_with_custom_cls():
    base_cls = type(group()(lambda: None))

    class MyGroup(base_cls):
        pass

    @group("mygrp", cls=MyGroup)
    def cli():
        pass

    assert isinstance(cli, MyGroup)
    assert cli.name == "mygrp"


def test_group_invalid_cls_raises():
    with pytest.raises(TypeError):
        @group(cls=int)
        def cli():
            pass
