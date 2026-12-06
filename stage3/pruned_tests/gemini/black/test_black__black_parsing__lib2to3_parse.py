from unittest.mock import MagicMock, patch
import pytest

from black.mode import TargetVersion
from black.nodes import Leaf, Node, syms
from black.parsing import InvalidInput, lib2to3_parse


def test_lib2to3_parse_valid_source_without_trailing_newline():
    node = lib2to3_parse("x = 1 + 2")

    assert isinstance(node, Node)
    assert node.type == syms.file_input


def test_lib2to3_parse_leaf_result_wrapped_in_file_input_node():
    fake_leaf = Leaf(1, "\n")
    fake_driver = MagicMock()
    fake_driver.parse_string.return_value = fake_leaf

    with (
        patch("black.parsing.get_grammars", return_value=[MagicMock(version=(3, 10))]),
        patch("black.parsing.driver.Driver", return_value=fake_driver),
    ):
        node = lib2to3_parse("\n")

    assert isinstance(node, Node)
    assert node.type == syms.file_input
    assert list(node.children) == [fake_leaf]


def test_lib2to3_parse_with_target_versions():
    versions = list(TargetVersion)
    if not versions:
        pytest.skip("No TargetVersion entries available")

    node = lib2to3_parse("def greet(name: str) -> str:\n    return name\n", versions)
    assert isinstance(node, Node)


def test_lib2to3_parse_empty_and_whitespace_source():
    empty_node = lib2to3_parse("")
    assert isinstance(empty_node, Node)

    ws_node = lib2to3_parse("   \n\t\n")
    assert isinstance(ws_node, Node)


def test_lib2to3_parse_syntax_error_raises_invalid_input_with_target_version():
    versions = list(TargetVersion)
    tv_arg = [versions[0]] if versions else ()

    with pytest.raises(InvalidInput) as exc_info:
        lib2to3_parse("def broken(:\n    pass\n", tv_arg)

    if tv_arg:
        assert f"for target version {max(tv_arg, key=lambda tv: tv.value).pretty()}" in str(
            exc_info.value
        )
    assert "ParseError:" in str(exc_info.value)


def test_lib2to3_parse_unclosed_parenthesis_raises_invalid_input():
    with pytest.raises(InvalidInput) as exc_info:
        lib2to3_parse("x = (1 + 2\n")

    assert "cannot parse" in str(exc_info.value)


def test_lib2to3_parse_invalid_source_type_raises_type_error():
    with pytest.raises(TypeError):
        lib2to3_parse(None)  # type: ignore[arg-type]
