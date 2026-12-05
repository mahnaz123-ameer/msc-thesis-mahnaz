import pytest

from mobile_banking import send_money


def create_wallets():
    return {
        101: {"balance": 50000.0},
        102: {"balance": 10000.0},
    }


def test_send_money_successfully():
    wallets = create_wallets()

    result = send_money(wallets, 101, 102, 1000)

    assert result[0] is True
    assert result[1].startswith("Sent 1000. Fee: ")
    assert wallets[101]["balance"] < 50000
    assert wallets[102]["balance"] == 11000.0


def test_send_money_updates_sender_balance():
    wallets = create_wallets()
    initial_balance = wallets[101]["balance"]

    result = send_money(wallets, 101, 102, 1000)

    assert result[0] is True
    assert wallets[101]["balance"] < initial_balance - 1000


def test_send_money_updates_receiver_balance():
    wallets = create_wallets()

    result = send_money(wallets, 101, 102, 1000)

    assert result[0] is True
    assert wallets[102]["balance"] == 11000.0


def test_send_money_wallet_not_found():
    wallets = create_wallets()

    result = send_money(wallets, 999, 102, 1000)

    assert result == (False, "Wallet not found")


def test_send_money_receiver_wallet_not_found():
    wallets = create_wallets()

    result = send_money(wallets, 101, 999, 1000)

    assert result == (False, "Wallet not found")


def test_send_money_both_wallets_not_found():
    wallets = {}

    result = send_money(wallets, 101, 102, 1000)

    assert result == (False, "Wallet not found")


def test_send_money_with_empty_wallets():
    wallets = {}

    result = send_money(wallets, 101, 102, 100)

    assert result == (False, "Wallet not found")


def test_send_money_with_zero_amount():
    wallets = create_wallets()

    result = send_money(wallets, 101, 102, 0)

    assert result == (False, "Amount must be positive")


@pytest.mark.parametrize("amount", [-1, -100, -0.01])
def test_send_money_with_negative_amount(amount):
    wallets = create_wallets()

    result = send_money(wallets, 101, 102, amount)

    assert result == (False, "Amount must be positive")


def test_send_money_exceeds_transaction_limit():
    wallets = create_wallets()

    result = send_money(wallets, 101, 102, 25001)

    assert result == (
        False,
        "Exceeds single transaction limit of 25,000",
    )


def test_send_money_at_transaction_limit():
    wallets = create_wallets()

    result = send_money(wallets, 101, 102, 25000)

    assert result[0] is True
    assert result[1].startswith("Sent 25000. Fee: ")


def test_send_money_insufficient_balance():
    wallets = create_wallets()
    wallets[101]["balance"] = 500

    result = send_money(wallets, 101, 102, 1000)

    assert result == (False, "Insufficient balance")
    assert wallets[101]["balance"] == 500
    assert wallets[102]["balance"] == 10000


def test_send_money_insufficient_balance_including_fee():
    wallets = create_wallets()
    wallets[101]["balance"] = 1005

    result = send_money(wallets, 101, 102, 1000)

    assert result == (
        False,
        "Insufficient balance including fee",
    )
    assert wallets[101]["balance"] == 1005
    assert wallets[102]["balance"] == 10000


def test_send_money_with_exact_total_deduction():
    wallets = create_wallets()
    amount = 1000
    fee = calculate_send_money_fee(amount)
    wallets[101]["balance"] = amount + fee

    result = send_money(wallets, 101, 102, amount)

    assert result[0] is True
    assert wallets[101]["balance"] == 0
    assert wallets[102]["balance"] == 10000 + amount


def test_send_money_does_not_modify_balances_on_failure():
    wallets = create_wallets()
    wallets[101]["balance"] = 500

    sender_before = wallets[101]["balance"]
    receiver_before = wallets[102]["balance"]

    send_money(wallets, 101, 102, 1000)

    assert wallets[101]["balance"] == sender_before
    assert wallets[102]["balance"] == receiver_before


def test_send_money_with_small_amount():
    wallets = create_wallets()

    result = send_money(wallets, 101, 102, 1)

    assert result[0] is True
    assert wallets[102]["balance"] == 10001.0


def test_send_money_with_decimal_amount():
    wallets = create_wallets()

    result = send_money(wallets, 101, 102, 250.50)

    assert result[0] is True
    assert wallets[102]["balance"] == 10250.50


def test_send_money_preserves_other_wallets():
    wallets = create_wallets()
    wallets[103] = {"balance": 20000.0}

    result = send_money(wallets, 101, 102, 1000)

    assert result[0] is True
    assert wallets[103]["balance"] == 20000.0


def test_send_money_between_same_wallet():
    wallets = create_wallets()
    initial_balance = wallets[101]["balance"]

    result = send_money(wallets, 101, 101, 1000)

    assert result[0] is True
    assert result[1].startswith("Sent 1000. Fee: ")
    assert wallets[101]["balance"] == initial_balance - calculate_send_money_fee(1000)


def test_send_money_multiple_transactions():
    wallets = create_wallets()

    result1 = send_money(wallets, 101, 102, 1000)
    result2 = send_money(wallets, 101, 102, 2000)

    assert result1[0] is True
    assert result2[0] is True
    assert wallets[102]["balance"] == 13000.0


def test_send_money_total_money_conservation():
    wallets = create_wallets()
    total_before = sum(wallet["balance"] for wallet in wallets.values())

    result = send_money(wallets, 101, 102, 1000)

    total_after = sum(wallet["balance"] for wallet in wallets.values())

    assert result[0] is True
    assert total_after < total_before


@pytest.mark.parametrize("amount", ["100", "invalid", None, [], {}])
def test_send_money_with_invalid_amount_type(amount):
    wallets = create_wallets()

    with pytest.raises(TypeError):
        send_money(wallets, 101, 102, amount)


def test_send_money_with_boolean_amount():
    wallets = create_wallets()

    result = send_money(wallets, 101, 102, True)

    assert result[0] is True
    assert wallets[102]["balance"] == 10001.0


def test_send_money_with_integer_wallet_ids():
    wallets = create_wallets()

    result = send_money(wallets, 101, 102, 500)

    assert result[0] is True


def test_send_money_with_string_wallet_ids():
    wallets = {
        "W101": {"balance": 50000.0},
        "W102": {"balance": 10000.0},
    }

    result = send_money(wallets, "W101", "W102", 500)

    assert result[0] is True
    assert wallets["W102"]["balance"] == 10500.0
