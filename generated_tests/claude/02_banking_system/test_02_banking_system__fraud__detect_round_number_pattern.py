import pytest
from fraud import detect_round_number_pattern


def txns(*amounts):
    return [{"amount": a} for a in amounts]


def test_five_round_transactions_detected():
    assert detect_round_number_pattern(txns(1000, 2000, 3000, 4000, 5000)) is True


def test_four_round_transactions_not_detected():
    assert detect_round_number_pattern(txns(1000, 2000, 3000, 4000)) is False


def test_mixed_transactions_counts_only_round():
    t = txns(1000, 2000, 3000, 4000, 1500, 250, 999)
    assert detect_round_number_pattern(t) is False
    t.append({"amount": 10000})
    assert detect_round_number_pattern(t) is True


def test_non_round_transactions():
    assert detect_round_number_pattern(txns(1500, 2500, 3500, 4500, 5500, 100)) is False


def test_custom_threshold():
    assert detect_round_number_pattern(txns(1000, 2000), threshold=2) is True
    assert detect_round_number_pattern(txns(1000, 2000), threshold=3) is False


def test_threshold_zero_with_non_round_transactions():
    assert detect_round_number_pattern(txns(123), threshold=0) is True


def test_zero_amount_counts_as_round():
    assert detect_round_number_pattern(txns(0), threshold=1) is True


def test_float_round_amount_counts():
    assert detect_round_number_pattern(txns(1000.0, 2000.0), threshold=2) is True


def test_float_non_round_amount():
    assert detect_round_number_pattern(txns(1000.5), threshold=1) is False


def test_negative_round_amount_counts():
    assert detect_round_number_pattern(txns(-1000), threshold=1) is True


def test_empty_list_returns_false():
    assert detect_round_number_pattern([]) is False


def test_none_returns_false():
    assert detect_round_number_pattern(None) is False


def test_empty_list_with_zero_threshold_returns_false():
    assert detect_round_number_pattern([], threshold=0) is False


def test_missing_amount_key_raises():
    with pytest.raises(KeyError):
        detect_round_number_pattern([{"value": 1000}])


def test_string_amount_raises():
    with pytest.raises(TypeError):
        detect_round_number_pattern([{"amount": "1000"}])
