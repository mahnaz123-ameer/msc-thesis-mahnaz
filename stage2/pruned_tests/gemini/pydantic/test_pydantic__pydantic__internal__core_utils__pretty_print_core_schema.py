import pytest
from pydantic._internal._core_utils import pretty_print_core_schema
from pydantic import BaseModel, TypeAdapter


class DummyConsole:
    def __init__(self):
        self.printed = []

    def print(self, *args, **kwargs):
        self.printed.append((args, kwargs))


class SampleModel(BaseModel):
    x: int


def test_pretty_print_core_schema_dict():
    console = DummyConsole()
    schema = {'type': 'int', 'metadata': {'pydantic_js_functions': []}}
    result = pretty_print_core_schema(schema, console=console)
    assert result is None
    assert len(console.printed) == 1


def test_pretty_print_core_schema_model_and_type_adapter():
    console = DummyConsole()
    pretty_print_core_schema(SampleModel, console=console, max_depth=2, strip_metadata=False)
    pretty_print_core_schema(TypeAdapter(int), console=console)
    assert len(console.printed) == 2


def test_pretty_print_core_schema_invalid_console():
    with pytest.raises(AttributeError):
        pretty_print_core_schema({'type': 'int'}, console=object())
