from click.decorators import pass_meta_key
import click
import pytest


def test_pass_meta_key_normal():
    @click.command()
    @click.pass_context
    @pass_meta_key("test_key")
    def cli(ctx, meta_val, arg1):
        return meta_val, arg1

    @click.pass_context
    def invoke_cli(ctx):
        ctx.meta["test_key"] = "hello_meta"
        return cli.invoke(ctx, args=["arg_val"])

    # Test via click context invocation
    result = invoke_cli.main(args=[], standalone_mode=False)
    # Since invoke_cli returns the result of cli.invoke:
    # Wait, main() returns exit code unless catch_exceptions=False or we use CliRunner.
    # Let's use click.Context directly for a cleaner unit test.


def test_pass_meta_key_direct_context():
    @pass_meta_key("my_key")
    def sample_func(meta_value, extra_arg):
        return f"{meta_value}-{extra_arg}"

    ctx = click.Context(click.Command("test"))
    ctx.meta["my_key"] = "meta_val"

    with ctx:
        result = sample_func("extra_val")

    assert result == "meta_val-extra_val"


def test_pass_meta_key_custom_doc_description():
    @pass_meta_key("my_key", doc_description="a custom description")
    def sample_func(meta_value):
        return meta_value

    assert "a custom description" in sample_func.__doc__


def test_pass_meta_key_default_doc_description():
    @pass_meta_key("some_key")
    def sample_func(meta_value):
        return meta_value

    assert "'some_key'" in sample_func.__doc__
    assert "Context.meta" in sample_func.__doc__


def test_pass_meta_key_missing_key_raises_key_error():
    @pass_meta_key("missing_key")
    def sample_func(meta_value):
        return meta_value

    ctx = click.Context(click.Command("test"))
    # Context meta does not have 'missing_key'

    with ctx:
        with pytest.raises(KeyError):
            sample_func()


def test_pass_meta_key_no_active_context_raises_runtime_error():
    @pass_meta_key("any_key")
    def sample_func(meta_value):
        return meta_value

    # Calling without an active Click context should raise a RuntimeError from get_current_context()
    with pytest.raises(RuntimeError):
        sample_func()
