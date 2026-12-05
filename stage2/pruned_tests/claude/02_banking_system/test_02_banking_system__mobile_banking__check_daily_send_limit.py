import pytest

from mobile_banking import check_daily_send_limit


@pytest.fixture
def wallets():
    return {
        "W1": {"balance": 50000, "sent_today": 10000},
        "W2": {"balance": 1000},
        "W3": {"sent_today": 25000},
    }


def test_within_limit(wallets):
    assert check_daily_send_limit(wallets, "W1", 5000) is True


def test_exactly_at_limit(wallets):
    assert check_daily_send_limit(wallets, "W1", 15000) is True


def test_exceeds_limit(wallets):
    assert check_daily_send_limit(wallets, "W1", 15001) is False


def test_no_sent_today_key_defaults_to_zero(wallets):
    assert check_daily_send_limit(wallets, "W2", 25000) is True
    assert check_daily_send_limit(wallets, "W2", 25000.01) is False


def test_limit_already_reached(wallets):
    assert check_daily_send_limit(wallets, "W3", 0) is True
    assert check_daily_send_limit(wallets, "W3", 1) is False


def test_custom_daily_limit(wallets):
    assert check_daily_send_limit(wallets, "W1", 5000, daily_limit=15000) is True
    assert check_daily_send_limit(wallets, "W1", 5001, daily_limit=15000) is False


def test_zero_amount(wallets):
    assert check_daily_send_limit(wallets, "W1", 0) is True


def test_negative_amount_reduces_total(wallets):
    assert check_daily_send_limit(wallets, "W3", -100) is True


def test_unknown_wallet_returns_false(wallets):
    assert check_daily_send_limit(wallets, "W999", 10) is False


def test_empty_wallets_returns_false():
    assert check_daily_send_limit({}, "W1", 10) is False


def test_does_not_modify_wallets(wallets):
    check_daily_send_limit(wallets, "W1", 100)
    assert wallets["W1"]["sent_today"] == 10000
    assert "sent_today" not in wallets["W2"]


def test_none_amount_raises_type_error(wallets):
    with pytest.raises(TypeError):
        check_daily_send_limit(wallets, "W1", None)


def test_wallets_none_raises_type_error():
    with pytest.raises(TypeError):
        check_daily_send_limit(None, "W1", 100)
