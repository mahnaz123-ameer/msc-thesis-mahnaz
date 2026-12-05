import copy

import pytest

from promotions import apply_voucher


# ---------- Helpers ----------

def voucher(type_="percent", value=10, min_order=0, max_discount=None,
            max_uses=None, used_count=0, active=True):
    return {
        "type": type_,
        "value": value,
        "min_order": min_order,
        "max_discount": max_discount,
        "max_uses": max_uses,
        "used_count": used_count,
        "active": active,
    }


def make_vouchers():
    return {
        "SAVE10": voucher("percent", 10),
        "SAVE20CAP": voucher("percent", 20, max_discount=100),
        "FLAT50": voucher("flat", 50, min_order=200),
        "OLD": voucher("percent", 15, active=False),
        "LIMITED": voucher("flat", 30, max_uses=2, used_count=1),
        "USEDUP": voucher("flat", 30, max_uses=2, used_count=2),
    }


# ---------- Normal cases: percent vouchers ----------

def test_percent_voucher_applies_discount():
    assert apply_voucher(make_vouchers(), "SAVE10", 1000) == (900, "Voucher applied")


def test_percent_voucher_below_cap():
    assert apply_voucher(make_vouchers(), "SAVE20CAP", 300) == (240, "Voucher applied")


def test_percent_voucher_capped_by_max_discount():
    assert apply_voucher(make_vouchers(), "SAVE20CAP", 1000) == (900, "Voucher applied")


def test_percent_voucher_exactly_at_cap():
    assert apply_voucher(make_vouchers(), "SAVE20CAP", 500) == (400, "Voucher applied")


def test_percent_voucher_without_cap_when_max_discount_zero():
    vouchers = {"P": voucher("percent", 50, max_discount=0)}
    assert apply_voucher(vouchers, "P", 1000) == (500, "Voucher applied")


def test_percent_voucher_without_cap_when_max_discount_none():
    vouchers = {"P": voucher("percent", 50, max_discount=None)}
    assert apply_voucher(vouchers, "P", 1000) == (500, "Voucher applied")


def test_hundred_percent_voucher_gives_zero_total():
    vouchers = {"FREE": voucher("percent", 100)}
    assert apply_voucher(vouchers, "FREE", 750) == (0, "Voucher applied")


def test_percent_over_hundred_is_clamped_to_zero():
    vouchers = {"BIG": voucher("percent", 150)}
    assert apply_voucher(vouchers, "BIG", 200) == (0, "Voucher applied")


def test_zero_percent_voucher_keeps_subtotal():
    vouchers = {"Z": voucher("percent", 0)}
    assert apply_voucher(vouchers, "Z", 123.45) == (123.45, "Voucher applied")


def test_percent_result_is_rounded_to_two_decimals():
    vouchers = {"P": voucher("percent", 15)}
    total, msg = apply_voucher(vouchers, "P", 99.99)
    assert msg == "Voucher applied"
    assert total == 84.99


def test_fractional_percent_value():
    vouchers = {"P": voucher("percent", 12.5)}
    assert apply_voucher(vouchers, "P", 80) == (70.0, "Voucher applied")


# ---------- Normal cases: flat vouchers ----------

def test_flat_voucher_applies_discount():
    assert apply_voucher(make_vouchers(), "FLAT50", 500) == (450, "Voucher applied")


def test_flat_voucher_larger_than_subtotal_gives_zero():
    vouchers = {"F": voucher("flat", 500)}
    assert apply_voucher(vouchers, "F", 120) == (0, "Voucher applied")


def test_flat_voucher_equal_to_subtotal_gives_zero():
    vouchers = {"F": voucher("flat", 120)}
    assert apply_voucher(vouchers, "F", 120) == (0, "Voucher applied")


def test_flat_voucher_ignores_max_discount():
    vouchers = {"F": voucher("flat", 300, max_discount=50)}
    assert apply_voucher(vouchers, "F", 1000) == (700, "Voucher applied")


def test_unknown_type_is_treated_as_flat():
    vouchers = {"X": voucher("fixed", 25)}
    assert apply_voucher(vouchers, "X", 100) == (75, "Voucher applied")


def test_type_check_is_case_sensitive():
    vouchers = {"X": voucher("Percent", 10)}
    assert apply_voucher(vouchers, "X", 100) == (90, "Voucher applied")
    vouchers = {"Y": voucher("Percent", 30)}
    assert apply_voucher(vouchers, "Y", 100) == (70, "Voucher applied")


def test_flat_voucher_float_result_is_rounded():
    vouchers = {"F": voucher("flat", 10.005)}
    total, _ = apply_voucher(vouchers, "F", 20.0)
    assert total == round(20.0 - 10.005, 2)


def test_flat_voucher_does_not_need_max_discount_key():
    vouchers = {"F": {"type": "flat", "value": 10, "min_order": 0,
                      "max_uses": None, "used_count": 0, "active": True}}
    assert apply_voucher(vouchers, "F", 50) == (40, "Voucher applied")


# ---------- Usage counting ----------

def test_successful_use_increments_used_count():
    vouchers = make_vouchers()
    apply_voucher(vouchers, "SAVE10", 100)
    assert vouchers["SAVE10"]["used_count"] == 1


def test_repeated_use_increments_each_time():
    vouchers = make_vouchers()
    for _ in range(3):
        apply_voucher(vouchers, "SAVE10", 100)
    assert vouchers["SAVE10"]["used_count"] == 3


def test_other_vouchers_unchanged_after_use():
    vouchers = make_vouchers()
    before = copy.deepcopy(vouchers)
    apply_voucher(vouchers, "SAVE10", 100)
    for code in vouchers:
        if code != "SAVE10":
            assert vouchers[code] == before[code]


def test_last_allowed_use_succeeds_then_limit_reached():
    vouchers = make_vouchers()
    assert apply_voucher(vouchers, "LIMITED", 100) == (70, "Voucher applied")
    assert vouchers["LIMITED"]["used_count"] == 2
    assert apply_voucher(vouchers, "LIMITED", 100) == (None, "Voucher limit reached")
    assert vouchers["LIMITED"]["used_count"] == 2


def test_used_up_voucher_is_rejected():
    assert apply_voucher(make_vouchers(), "USEDUP", 100) == (None, "Voucher limit reached")


def test_used_count_above_max_is_rejected():
    vouchers = {"V": voucher(max_uses=1, used_count=5)}
    assert apply_voucher(vouchers, "V", 100) == (None, "Voucher limit reached")


def test_max_uses_zero_means_unlimited():
    vouchers = {"V": voucher("flat", 5, max_uses=0, used_count=1000)}
    assert apply_voucher(vouchers, "V", 100) == (95, "Voucher applied")
    assert vouchers["V"]["used_count"] == 1001


def test_max_uses_none_means_unlimited():
    vouchers = {"V": voucher("flat", 5, max_uses=None, used_count=999)}
    assert apply_voucher(vouchers, "V", 100) == (95, "Voucher applied")


# ---------- Minimum order ----------

def test_subtotal_below_min_order_is_rejected():
    assert apply_voucher(make_vouchers(), "FLAT50", 199.99) == (
        None,
        "Minimum order 200 required",
    )


def test_subtotal_equal_to_min_order_is_accepted():
    assert apply_voucher(make_vouchers(), "FLAT50", 200) == (150, "Voucher applied")


def test_min_order_message_uses_float_value():
    vouchers = {"V": voucher(min_order=99.5)}
    assert apply_voucher(vouchers, "V", 50) == (None, "Minimum order 99.5 required")


def test_zero_subtotal_with_zero_min_order():
    vouchers = {"V": voucher("flat", 10)}
    assert apply_voucher(vouchers, "V", 0) == (0, "Voucher applied")


def test_negative_subtotal_below_min_order_is_rejected():
    vouchers = {"V": voucher(min_order=0)}
    assert apply_voucher(vouchers, "V", -10) == (None, "Minimum order 0 required")


# ---------- Rejections ----------

def test_unknown_code_is_invalid():
    assert apply_voucher(make_vouchers(), "NOPE", 100) == (None, "Invalid voucher")


def test_code_is_case_sensitive():
    assert apply_voucher(make_vouchers(), "save10", 100) == (None, "Invalid voucher")


def test_empty_vouchers_is_invalid():
    assert apply_voucher({}, "SAVE10", 100) == (None, "Invalid voucher")


def test_inactive_voucher_is_expired():
    assert apply_voucher(make_vouchers(), "OLD", 100) == (None, "Voucher expired")


def test_rejections_do_not_increment_used_count():
    vouchers = make_vouchers()
    before = copy.deepcopy(vouchers)
    apply_voucher(vouchers, "OLD", 100)
    apply_voucher(vouchers, "USEDUP", 100)
    apply_voucher(vouchers, "FLAT50", 10)
    apply_voucher(vouchers, "NOPE", 100)
    assert vouchers == before


# ---------- Check order ----------

def test_expired_checked_before_limit():
    vouchers = {"V": voucher(active=False, max_uses=1, used_count=1)}
    assert apply_voucher(vouchers, "V", 100) == (None, "Voucher expired")


def test_limit_checked_before_min_order():
    vouchers = {"V": voucher(max_uses=1, used_count=1, min_order=500)}
    assert apply_voucher(vouchers, "V", 100) == (None, "Voucher limit reached")


def test_expired_checked_before_min_order():
    vouchers = {"V": voucher(active=False, min_order=500)}
    assert apply_voucher(vouchers, "V", 100) == (None, "Voucher expired")


# ---------- Return value shape ----------

def test_success_returns_number_and_message():
    total, msg = apply_voucher(make_vouchers(), "SAVE10", 100)
    assert isinstance(total, (int, float))
    assert msg == "Voucher applied"


def test_failure_returns_none_total():
    total, msg = apply_voucher(make_vouchers(), "NOPE", 100)
    assert total is None
    assert isinstance(msg, str)


# ---------- Invalid inputs ----------

def test_none_vouchers_raises_type_error():
    with pytest.raises(TypeError):
        apply_voucher(None, "SAVE10", 100)


def test_unhashable_code_raises_type_error():
    with pytest.raises(TypeError):
        apply_voucher(make_vouchers(), ["SAVE10"], 100)


def test_none_subtotal_raises_type_error():
    with pytest.raises(TypeError):
        apply_voucher(make_vouchers(), "SAVE10", None)


def test_string_subtotal_raises_type_error():
    with pytest.raises(TypeError):
        apply_voucher(make_vouchers(), "SAVE10", "100")


def test_invalid_subtotal_does_not_increment_used_count():
    vouchers = make_vouchers()
    with pytest.raises(TypeError):
        apply_voucher(vouchers, "SAVE10", "100")
    assert vouchers["SAVE10"]["used_count"] == 0


def test_voucher_missing_active_key_raises_key_error():
    vouchers = {"V": voucher()}
    del vouchers["V"]["active"]
    with pytest.raises(KeyError):
        apply_voucher(vouchers, "V", 100)


def test_voucher_missing_min_order_key_raises_key_error():
    vouchers = {"V": voucher()}
    del vouchers["V"]["min_order"]
    with pytest.raises(KeyError):
        apply_voucher(vouchers, "V", 100)


def test_percent_voucher_missing_max_discount_raises_key_error():
    vouchers = {"V": voucher("percent")}
    del vouchers["V"]["max_discount"]
    with pytest.raises(KeyError):
        apply_voucher(vouchers, "V", 100)


def test_voucher_record_none_raises_type_error():
    with pytest.raises(TypeError):
        apply_voucher({"V": None}, "V", 100)


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "code, subtotal, expected",
    [
        ("SAVE10", 100, (90, "Voucher applied")),
        ("SAVE10", 0, (0, "Voucher applied")),
        ("SAVE20CAP", 100, (80, "Voucher applied")),
        ("SAVE20CAP", 2000, (1900, "Voucher applied")),
        ("FLAT50", 200, (150, "Voucher applied")),
        ("FLAT50", 199, (None, "Minimum order 200 required")),
        ("OLD", 100, (None, "Voucher expired")),
        ("LIMITED", 100, (70, "Voucher applied")),
        ("USEDUP", 100, (None, "Voucher limit reached")),
        ("MISSING", 100, (None, "Invalid voucher")),
    ],
)
def test_voucher_table(code, subtotal, expected):
    assert apply_voucher(make_vouchers(), code, subtotal) == expected
