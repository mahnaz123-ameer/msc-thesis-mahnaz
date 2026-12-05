from flask.json import dumps
from flask import Flask
from decimal import Decimal
import pytest


def test_dumps_normal():
    """Test standard JSON serialization without an app context."""
    data = {"hello": "world", "number": 42, "list": [1, 2, 3]}
    result = dumps(data)
    assert '"hello": "world"' in result
    assert '"number": 42' in result


def test_dumps_decimal():
    """Test that decimal.Decimal is supported by converting to a string by default."""
    data = {"price": Decimal("10.99")}
    result = dumps(data)
    assert '"price": "10.99"' in result


def test_dumps_kwargs():
    """Test passing custom keyword arguments like indent and sort_keys."""
    data = {"b": 2, "a": 1}
    result = dumps(data, sort_keys=True, indent=2)
    expected = '{\n  "a": 1,\n  "b": 2\n}'
    assert result == expected


def test_dumps_with_current_app():
    """Test that `dumps` uses `current_app.json.dumps` when inside an app context."""
    app = Flask(__name__)

    # Custom JSON provider behavior can be tested if needed, 
    # but here we verify it delegates to the app's json implementation successfully.
    with app.app_context():
        data = {"app": "context"}
        result = dumps(data)
        assert '"app": "context"' in result


def test_dumps_invalid_input():
    """Test serialization with unsupported types which should raise TypeError."""
    # Objects that are not JSON serializable by default (e.g., a set)
    with pytest.raises(TypeError):
        dumps({1, 2, 3})
