import pytest
from attr.validators import set_disabled, _get_run_validators


@pytest.fixture(autouse=True)
def reset_validator_state():
    """Ensure validator state is reset to default (enabled) after each test."""
    yield
    set_disabled(False)


def test_set_disabled_true():
    """Test that setting disabled to True disables validators."""
    set_disabled(True)
    assert _get_run_validators() is False


def test_set_disabled_false():
    """Test that setting disabled to False enables validators."""
    # First disable, then enable
    set_disabled(True)
    assert _get_run_validators() is False

    set_disabled(False)
    assert _get_run_validators() is True


@pytest.mark.parametrize("invalid_input", [1, 0, "True", "False", None, 1.0])
def test_set_disabled_invalid_types(invalid_input):
    """Test that passing non-boolean values might still work or raise if type checking applies.
    
    Since set_disabled directly calls `not disabled`, truthiness is evaluated. 
    We verify the function handles various truthy/falsy inputs according to standard Python `not`.
    """
    set_disabled(invalid_input)
    # If invalid_input is truthy (e.g. 1, "True", 1.0), `not disabled` becomes False.
    # If invalid_input is falsy (e.g. 0, None), `not disabled` becomes True.
    expected_state = not bool(invalid_input)
    assert _get_run_validators() == expected_state
