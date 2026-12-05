import pytest

from fraud import should_block_transaction


def test_high_risk_blocked():
    assert should_block_transaction(90) is True


def test_low_risk_not_blocked():
    assert should_block_transaction(10) is False


def test_exactly_threshold_blocked():
    assert should_block_transaction(70) is True


def test_just_below_threshold_not_blocked():
    assert should_block_transaction(69.99) is False


def test_zero_risk_not_blocked():
    assert should_block_transaction(0) is False


def test_max_risk_blocked():
    assert should_block_transaction(100) is True


def test_custom_threshold():
    assert should_block_transaction(50, threshold=50) is True
    assert should_block_transaction(49, threshold=50) is False


def test_zero_threshold_blocks_everything_non_negative():
    assert should_block_transaction(0, threshold=0) is True


def test_negative_risk_score_not_blocked():
    assert should_block_transaction(-10) is False


def test_float_risk_score():
    assert should_block_transaction(70.5) is True


def test_none_risk_score_raises_type_error():
    with pytest.raises(TypeError):
        should_block_transaction(None)


def test_string_risk_score_raises_type_error():
    with pytest.raises(TypeError):
        should_block_transaction("80")
