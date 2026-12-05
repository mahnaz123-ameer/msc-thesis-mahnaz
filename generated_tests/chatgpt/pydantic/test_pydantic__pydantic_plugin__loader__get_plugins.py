from pydantic.plugin._loader import get_plugins
import pytest


def test_get_plugins_01_baseline_example():
    result = get_plugins()
    assert type(result).__name__ == 'dict_values'
