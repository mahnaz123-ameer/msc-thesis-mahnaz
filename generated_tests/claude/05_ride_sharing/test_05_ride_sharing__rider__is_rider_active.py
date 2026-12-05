import pytest
from rider import is_rider_active


@pytest.fixture
def riders():
    return {
        "U1": {"name": "Alice", "active": True},
        "U2": {"name": "Bob", "active": False},
    }


def test_active_rider_returns_true(riders):
    assert is_rider_active(riders, "U1") is True


def test_inactive_rider_returns_false(riders):
    assert is_rider_active(riders, "U2") is False


def test_unknown_rider_returns_false(riders):
    assert is_rider_active(riders, "X") is False


def test_empty_riders_returns_false():
    assert is_rider_active({}, "U1") is False


def test_none_id_returns_false(riders):
    assert is_rider_active(riders, None) is False


def test_returns_stored_value_unchanged():
    assert is_rider_active({"U1": {"active": 1}}, "U1") == 1
    assert is_rider_active({"U1": {"active": None}}, "U1") is None


def test_does_not_modify_riders(riders):
    snapshot = {k: dict(v) for k, v in riders.items()}
    is_rider_active(riders, "U1")
    assert riders == snapshot


def test_missing_active_key_raises_key_error():
    with pytest.raises(KeyError):
        is_rider_active({"U1": {"name": "Alice"}}, "U1")


def test_none_riders_raises_type_error():
    with pytest.raises(TypeError):
        is_rider_active(None, "U1")


def test_unhashable_id_raises_type_error(riders):
    with pytest.raises(TypeError):
        is_rider_active(riders, ["U1"])
