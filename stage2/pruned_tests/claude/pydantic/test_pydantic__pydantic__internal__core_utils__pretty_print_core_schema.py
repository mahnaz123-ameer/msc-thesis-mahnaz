import sys
import types

import pytest
from pydantic._internal._core_utils import pretty_print_core_schema


@pytest.fixture
def fake_rich(monkeypatch):
    calls = []

    def pprint(obj, console=None, max_depth=None):
        calls.append({"obj": obj, "console": console, "max_depth": max_depth})

    rich = types.ModuleType("rich")
    pretty = types.ModuleType("rich.pretty")
    pretty.pprint = pprint
    rich.pretty = pretty
    monkeypatch.setitem(sys.modules, "rich", rich)
    monkeypatch.setitem(sys.modules, "rich.pretty", pretty)
    return calls


def _contains(obj, key):
    if isinstance(obj, dict):
        return key in obj or any(_contains(v, key) for v in obj.values())
    if isinstance(obj, (list, tuple)):
        return any(_contains(v, key) for v in obj)
    return False


def test_prints_simple_schema(fake_rich):
    pretty_print_core_schema({"type": "int"})
    assert len(fake_rich) == 1
    assert fake_rich[0]["obj"] == {"type": "int"}


def test_returns_none(fake_rich):
    assert pretty_print_core_schema({"type": "str"}) is None


def test_console_and_max_depth_forwarded(fake_rich):
    console = object()
    pretty_print_core_schema({"type": "int"}, console=console, max_depth=3)
    assert fake_rich[0]["console"] is console
    assert fake_rich[0]["max_depth"] == 3


def test_defaults_none(fake_rich):
    pretty_print_core_schema({"type": "int"})
    assert fake_rich[0]["console"] is None
    assert fake_rich[0]["max_depth"] is None


def test_basemodel_class_uses_core_schema(fake_rich):
    from pydantic import BaseModel

    class M(BaseModel):
        x: int

    pretty_print_core_schema(M)
    printed = fake_rich[0]["obj"]
    assert isinstance(printed, dict)
    assert printed["type"] in ("model", "definitions")


def test_type_adapter(fake_rich):
    from pydantic import TypeAdapter

    pretty_print_core_schema(TypeAdapter(int))
    assert fake_rich[0]["obj"]["type"] == "int"


def test_pydantic_dataclass(fake_rich):
    import pydantic.dataclasses

    @pydantic.dataclasses.dataclass
    class D:
        a: int

    pretty_print_core_schema(D)
    printed = fake_rich[0]["obj"]
    assert isinstance(printed, dict)
    assert "type" in printed


def test_metadata_stripped_by_default(fake_rich):
    from pydantic import TypeAdapter

    schema = {"type": "int", "metadata": {"pydantic_js_functions": []}}
    pretty_print_core_schema(schema)
    assert not _contains(fake_rich[0]["obj"], "pydantic_js_functions")


def test_metadata_kept_when_not_stripping(fake_rich):
    schema = {"type": "int", "metadata": {"pydantic_js_functions": []}}
    pretty_print_core_schema(schema, strip_metadata=False)
    assert _contains(fake_rich[0]["obj"], "metadata")


def test_custom_metadata_kept(fake_rich):
    schema = {"type": "int", "metadata": {"my_custom_key": 1}}
    pretty_print_core_schema(schema)
    assert _contains(fake_rich[0]["obj"], "my_custom_key")


def test_nested_schema(fake_rich):
    schema = {"type": "list", "items_schema": {"type": "int"}}
    pretty_print_core_schema(schema)
    assert fake_rich[0]["obj"]["items_schema"] == {"type": "int"}


def test_keyword_only_arguments(fake_rich):
    with pytest.raises(TypeError):
        pretty_print_core_schema({"type": "int"}, None)


def test_missing_rich_raises_import_error(monkeypatch):
    monkeypatch.setitem(sys.modules, "rich", None)
    monkeypatch.setitem(sys.modules, "rich.pretty", None)
    with pytest.raises(ImportError):
        pretty_print_core_schema({"type": "int"})
