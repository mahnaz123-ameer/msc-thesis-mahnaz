import click
from click.decorators import group

def test_group_without_name_returns_decorator():
    assert callable(group())
def test_group_named_decorator_uses_name():
    @group("alpha")
    def cli(): pass
    assert isinstance(cli, click.Group) and cli.name == "alpha"
def test_group_uses_function_name_by_default():
    @group()
    def hello_world(): pass
    assert hello_world.name == "hello-world"
def test_group_accepts_callable_directly():
    def cli(): pass
    result = group(cli)
    assert isinstance(result, click.Group)
def test_group_can_register_command():
    @group("root")
    def cli(): pass
    @cli.command()
    def child(): pass
    assert "child" in cli.commands
def test_group_preserves_help_text():
    @group("help-root", help="Root help")
    def cli(): pass
    assert cli.help == "Root help"
def test_group_accepts_custom_cls():
    class CustomGroup(click.Group): pass
    @group("custom", cls=CustomGroup)
    def cli(): pass
    assert isinstance(cli, CustomGroup)
def test_group_passes_invoke_without_command():
    @group("invoke-root", invoke_without_command=True)
    def cli(): pass
    assert cli.invoke_without_command is True
def test_group_accepts_short_name():
    @group("x")
    def cli(): pass
    assert cli.name == "x"
def test_group_commands_start_empty():
    @group("empty-root")
    def cli(): pass
    assert cli.commands == {}
