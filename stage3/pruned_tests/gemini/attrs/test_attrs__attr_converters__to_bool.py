import pytest
from attr.converters import to_bool


@pytest.mark.parametrize(
    "val",
    [True,  "TRUE",   "T",  "YES",  "Y",  "ON", "1", 1],
)
def test_to_bool_true_values(val):
    assert to_bool(val) is True


@pytest.mark.parametrize(
    "val",
    [False,  "FALSE",   "F",  "NO",  "N",  "OFF", "0", 0],
)
def test_to_bool_false_values(val):
    assert to_bool(val) is False


@pytest.mark.parametrize(
    "val",
    ["",   2, -1, None, [], {}, 1.5],
)
def test_to_bool_invalid_values(val):
    with pytest.raises(ValueError, match="Cannot convert value to bool"):
        to_bool(val)
