import copy

import pytest

from mobile_banking import send_money


FEE_TARGET = "mobile_banking.calculate_send_money_fee"


# ---------- Helpers & fixtures ----------

def make_wallets():
    return {
        "W1": {"balance": 10000},
        "W2": {"balance": 500},
        "W3": {"balance": 30000},
    }


@pytest.fixture
def flat_fee(monkeypatch):
    """Replace the fee calculation with a flat fee of 5."""
    calls = []

    def fake_fee(amount):
        calls.append(amount)
        return 5

    monkeypatch.setattr(FEE_TARGET, fake_fee, raising=False)
    return calls


@pytest.fixture
def zero_fee(monkeypatch):
    monkeypatch.setattr(FEE_TARGET, lambda amount: 0, raising=False)


@pytest.fixture
def percent_fee(monkeypatch):
    """Fee of 1% of the amount."""
    monkeypatch.setattr(FEE_TARGET, lambda amount: amount * 0.01, raising=False)


def parse_fee(message):
    return float(message.split("Fee: ")[1])


# ---------- Normal cases (fee controlled) ----------

def test_successful_send_returns_true_and_message(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W1", "W2", 1000) == (True, "Sent 1000. Fee: 5")


def test_sender_is_debited_amount_plus_fee(flat_fee):
    wallets = make_wallets()
    send_money(wallets, "W1", "W2", 1000)
    assert wallets["W1"]["balance"] == 10000 - 1000 - 5


def test_receiver_is_credited_amount_only(flat_fee):
    wallets = make_wallets()
    send_money(wallets, "W1", "W2", 1000)
    assert wallets["W2"]["balance"] == 1500


def test_fee_is_calculated_from_amount(flat_fee):
    wallets = make_wallets()
    send_money(wallets, "W1", "W2", 1234)
    assert flat_fee == [1234]


def test_third_wallet_is_not_affected(flat_fee):
    wallets = make_wallets()
    send_money(wallets, "W1", "W2", 1000)
    assert wallets["W3"] == {"balance": 30000}


def test_zero_fee_moves_exact_amount(zero_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W1", "W2", 700) == (True, "Sent 700. Fee: 0")
    assert wallets["W1"]["balance"] == 9300
    assert wallets["W2"]["balance"] == 1200


def test_percentage_fee_is_applied(percent_fee):
    wallets = make_wallets()
    ok, msg = send_money(wallets, "W1", "W2", 2000)
    assert ok is True
    assert msg == "Sent 2000. Fee: 20.0"
    assert wallets["W1"]["balance"] == pytest.approx(7980)
    assert wallets["W2"]["balance"] == 2500


def test_float_amount_is_supported(flat_fee):
    wallets = make_wallets()
    ok, msg = send_money(wallets, "W1", "W2", 99.5)
    assert ok is True
    assert msg == "Sent 99.5. Fee: 5"
    assert wallets["W1"]["balance"] == pytest.approx(10000 - 104.5)
    assert wallets["W2"]["balance"] == pytest.approx(599.5)


def test_multiple_sequential_sends(flat_fee):
    wallets = make_wallets()
    send_money(wallets, "W1", "W2", 100)
    send_money(wallets, "W2", "W1", 50)
    assert wallets["W1"]["balance"] == 10000 - 105 + 50
    assert wallets["W2"]["balance"] == 500 + 100 - 55


def test_integer_wallet_ids_work(flat_fee):
    wallets = {1: {"balance": 100}, 2: {"balance": 0}}
    assert send_money(wallets, 1, 2, 50) == (True, "Sent 50. Fee: 5")
    assert wallets[1]["balance"] == 45
    assert wallets[2]["balance"] == 50


# ---------- Normal cases (real fee function) ----------

def test_real_fee_send_succeeds_and_conserves_money():
    wallets = make_wallets()
    ok, msg = send_money(wallets, "W1", "W2", 1000)
    assert ok is True
    assert msg.startswith("Sent 1000. Fee: ")
    fee = parse_fee(msg)
    assert fee >= 0
    assert wallets["W2"]["balance"] == 1500
    assert wallets["W1"]["balance"] == pytest.approx(10000 - 1000 - fee)


# ---------- Edge cases: transaction limit ----------

def test_exactly_25000_is_allowed(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W3", "W1", 25000) == (True, "Sent 25000. Fee: 5")
    assert wallets["W3"]["balance"] == 30000 - 25005
    assert wallets["W1"]["balance"] == 35000


def test_just_above_25000_is_rejected(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W3", "W1", 25000.01) == (
        False,
        "Exceeds single transaction limit of 25,000",
    )


def test_25001_is_rejected(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W3", "W1", 25001) == (
        False,
        "Exceeds single transaction limit of 25,000",
    )


def test_limit_rejection_leaves_state_unchanged(flat_fee):
    wallets = make_wallets()
    before = copy.deepcopy(wallets)
    send_money(wallets, "W3", "W1", 26000)
    assert wallets == before
    assert flat_fee == []


def test_over_limit_with_low_balance_reports_insufficient(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W2", "W1", 30000) == (False, "Insufficient balance")


# ---------- Edge cases: balance and fee ----------

def test_amount_greater_than_balance_is_rejected(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W2", "W1", 501) == (False, "Insufficient balance")


def test_amount_equal_to_balance_fails_due_to_fee(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W2", "W1", 500) == (
        False,
        "Insufficient balance including fee",
    )


def test_amount_equal_to_balance_with_zero_fee_succeeds(zero_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W2", "W1", 500) == (True, "Sent 500. Fee: 0")
    assert wallets["W2"]["balance"] == 0


def test_amount_plus_fee_exactly_equal_to_balance_succeeds(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W2", "W1", 495) == (True, "Sent 495. Fee: 5")
    assert wallets["W2"]["balance"] == 0
    assert wallets["W1"]["balance"] == 10495


def test_amount_plus_fee_one_over_balance_is_rejected(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W2", "W1", 496) == (
        False,
        "Insufficient balance including fee",
    )


def test_insufficient_fee_leaves_state_unchanged(flat_fee):
    wallets = make_wallets()
    before = copy.deepcopy(wallets)
    send_money(wallets, "W2", "W1", 499)
    assert wallets == before


def test_insufficient_balance_does_not_compute_fee(flat_fee):
    wallets = make_wallets()
    send_money(wallets, "W2", "W1", 10000)
    assert flat_fee == []


def test_zero_balance_sender_is_rejected(flat_fee):
    wallets = {"A": {"balance": 0}, "B": {"balance": 0}}
    assert send_money(wallets, "A", "B", 1) == (False, "Insufficient balance")


# ---------- Edge cases: non-positive amounts ----------

def test_zero_amount_is_rejected(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W1", "W2", 0) == (False, "Amount must be positive")


def test_negative_amount_is_rejected(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W1", "W2", -100) == (False, "Amount must be positive")


def test_negative_amount_leaves_state_unchanged(flat_fee):
    wallets = make_wallets()
    before = copy.deepcopy(wallets)
    send_money(wallets, "W1", "W2", -100)
    assert wallets == before
    assert flat_fee == []


def test_zero_amount_with_zero_balance_reports_not_positive(flat_fee):
    wallets = {"A": {"balance": 0}, "B": {"balance": 0}}
    assert send_money(wallets, "A", "B", 0) == (False, "Amount must be positive")


def test_negative_sender_balance_with_zero_amount_reports_insufficient(flat_fee):
    wallets = {"A": {"balance": -10}, "B": {"balance": 0}}
    assert send_money(wallets, "A", "B", 0) == (False, "Insufficient balance")


def test_smallest_positive_amount_is_allowed(zero_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W1", "W2", 0.01)[0] is True


# ---------- Edge cases: wallet existence ----------

def test_unknown_sender_returns_not_found(flat_fee):
    assert send_money(make_wallets(), "NOPE", "W2", 100) == (False, "Wallet not found")


def test_unknown_receiver_returns_not_found(flat_fee):
    assert send_money(make_wallets(), "W1", "NOPE", 100) == (False, "Wallet not found")


def test_both_unknown_returns_not_found(flat_fee):
    assert send_money(make_wallets(), "X", "Y", 100) == (False, "Wallet not found")


def test_empty_wallets_returns_not_found(flat_fee):
    assert send_money({}, "W1", "W2", 100) == (False, "Wallet not found")


def test_not_found_checked_before_amount(flat_fee):
    assert send_money(make_wallets(), "W1", "NOPE", -5) == (False, "Wallet not found")


def test_not_found_leaves_state_unchanged(flat_fee):
    wallets = make_wallets()
    before = copy.deepcopy(wallets)
    send_money(wallets, "W1", "NOPE", 100)
    assert wallets == before


def test_wallet_id_is_case_sensitive(flat_fee):
    assert send_money(make_wallets(), "w1", "W2", 100) == (False, "Wallet not found")


# ---------- Edge case: same wallet ----------

def test_send_to_self_only_deducts_fee(flat_fee):
    wallets = make_wallets()
    assert send_money(wallets, "W1", "W1", 1000) == (True, "Sent 1000. Fee: 5")
    assert wallets["W1"]["balance"] == 9995


# ---------- Return value shape ----------

def test_return_value_is_two_tuple_of_bool_and_str(flat_fee):
    result = send_money(make_wallets(), "W1", "W2", 10)
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], bool)
    assert isinstance(result[1], str)


# ---------- Invalid inputs ----------

def test_none_wallets_raises_type_error(flat_fee):
    with pytest.raises(TypeError):
        send_money(None, "W1", "W2", 100)


def test_unhashable_wallet_id_raises_type_error(flat_fee):
    with pytest.raises(TypeError):
        send_money(make_wallets(), ["W1"], "W2", 100)


def test_none_amount_raises_type_error(flat_fee):
    with pytest.raises(TypeError):
        send_money(make_wallets(), "W1", "W2", None)


def test_string_amount_raises_type_error(flat_fee):
    with pytest.raises(TypeError):
        send_money(make_wallets(), "W1", "W2", "100")


def test_invalid_amount_type_leaves_state_unchanged(flat_fee):
    wallets = make_wallets()
    before = copy.deepcopy(wallets)
    with pytest.raises(TypeError):
        send_money(wallets, "W1", "W2", "100")
    assert wallets == before


def test_wallet_missing_balance_key_raises_key_error(flat_fee):
    wallets = {"W1": {}, "W2": {"balance": 0}}
    with pytest.raises(KeyError):
        send_money(wallets, "W1", "W2", 100)


# ---------- Parametrized amount table (flat fee of 5, sender balance 10,000) ----------

@pytest.mark.parametrize(
    "amount, expected",
    [
        (1, (True, "Sent 1. Fee: 5")),
        (5000, (True, "Sent 5000. Fee: 5")),
        (9995, (True, "Sent 9995. Fee: 5")),
        (9996, (False, "Insufficient balance including fee")),
        (10000, (False, "Insufficient balance including fee")),
        (10001, (False, "Insufficient balance")),
        (0, (False, "Amount must be positive")),
        (-1, (False, "Amount must be positive")),
    ],
)
def test_amount_table(flat_fee, amount, expected):
    assert send_money(make_wallets(), "W1", "W2", amount) == expected


@pytest.mark.parametrize(
    "amount, expected",
    [
        (24999, (True, "Sent 24999. Fee: 5")),
        (25000, (True, "Sent 25000. Fee: 5")),
        (25001, (False, "Exceeds single transaction limit of 25,000")),
        (29995, (False, "Exceeds single transaction limit of 25,000")),
    ],
)
def test_limit_table(flat_fee, amount, expected):
    assert send_money(make_wallets(), "W3", "W1", amount) == expected
