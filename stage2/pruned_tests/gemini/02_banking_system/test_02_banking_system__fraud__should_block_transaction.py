import pytest
from fraud import should_block_transaction


def test_normal_case_below_threshold():
    # Risk score well below the default threshold
    assert should_block_transaction(45) is False


def test_normal_case_above_threshold():
    # Risk score well above the default threshold
    assert should_block_transaction(85) is True


def test_edge_case_exactly_at_default_threshold():
    # Risk score exactly equal to the default threshold (70)
    assert should_block_transaction(70) is True


def test_edge_case_just_below_default_threshold():
    # Risk score just below the default threshold
    assert should_block_transaction(69) is False


def test_edge_case_just_above_default_threshold():
    # Risk score just above the default threshold
    assert should_block_transaction(71) is True


def test_custom_threshold_below():
    # Risk score below a custom threshold
    assert should_block_transaction(30, threshold=50) is False


def test_custom_threshold_above():
    # Risk score above a custom threshold
    assert should_block_transaction(60, threshold=50) is True


def test_custom_threshold_exact():
    # Risk score exactly equal to a custom threshold
    assert should_block_transaction(50, threshold=50) is True


def test_extreme_risk_scores():
    # Zero risk score
    assert should_block_transaction(0) is False
    # Very high risk score
    assert should_block_transaction(9999) is True


def test_negative_risk_score():
    # Negative risk scores should not be blocked with default threshold
    assert should_block_transaction(-10) is False


def test_float_risk_score_and_threshold():
    # Testing with floating point numbers
    assert should_block_transaction(70.0, threshold=70.0) is True
    assert should_block_transaction(69.9, threshold=70.0) is False
    assert should_block_transaction(70.1, threshold=70.0) is True


def test_invalid_input_types():
    # Invalid types should raise a TypeError when compared
    with pytest.raises(TypeError):
        should_block_transaction("70")

    with pytest.raises(TypeError):
        should_block_transaction(70, threshold="70")

    with pytest.raises(TypeError):
        should_block_transaction(None)
