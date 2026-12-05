import pytest

from mobile_banking import check_monthly_transaction_limit


@pytest.fixture
def wallets():
    return {
        "W1": {"monthly_total": 150000},
        "W2": {"monthly_total": 200000},
        "W3": {"monthly_total": 200001},
        "W4": {"balance": 10},
    }


def test_below_limit(wallets):
    assert check_monthly_transaction_limit(wallets, "W1") is True


def test_exactly_at_limit(wallets):
    assert check_monthly_transaction_limit(wallets, "W2") is True


def test_above_limit(wallets):
    assert check_monthly_transaction_limit(wallets, "W3") is False


def test_missing_monthly_total_defaults_to_zero(wallets):
    assert check_monthly_transaction_limit(wallets, "W4") is True


def test_custom_limit(wallets):
    assert check_monthly_transaction_limit(wallets, "W1", daily_limit=150000) is True
    assert check_monthly_transaction_limit(wallets, "W1", daily_limit=149999) is False


def test_zero_limit_with_zero_total(wallets):
    assert check_monthly_transaction_limit(wallets, "W4", daily_limit=0) is True


def test_unknown_wallet_returns_false(wallets):
    assert check_monthly_transaction_limit(wallets, "W999") is False


def test_empty_wallets_returns_false():
    assert check_monthly_transaction_limit({}, "W1") is False


def test_float_total():
    assert check_monthly_transaction_limit({"W": {"monthly_total": 199999.99}}, "W") is True


def test_none_total_raises_type_error():
    with pytest.raises(TypeError):
        check_monthly_transaction_limit({"W": {"monthly_total": None}}, "W")


def test_wallets_none_raises_type_error():
    with pytest.raises(TypeError):
        check_monthly_transaction_limit(None, "W1")
