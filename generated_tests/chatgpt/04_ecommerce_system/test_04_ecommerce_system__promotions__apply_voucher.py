import pytest
from promotions import apply_voucher


def make_voucher(
    active=True,
    max_uses=10,
    used_count=0,
    min_order=0,
    voucher_type="percent",
    value=10,
    max_discount=0,
):
    return {
        "active": active,
        "max_uses": max_uses,
        "used_count": used_count,
        "min_order": min_order,
        "type": voucher_type,
        "value": value,
        "max_discount": max_discount,
    }


def test_apply_valid_percentage_voucher():
    vouchers = {"SAVE10": make_voucher(value=10)}

    result = apply_voucher(vouchers, "SAVE10", 100)

    assert result == (90.0, "Voucher applied")
    assert vouchers["SAVE10"]["used_count"] == 1


def test_apply_percentage_voucher_with_decimal_subtotal():
    vouchers = {"SAVE10": make_voucher(value=10)}

    result = apply_voucher(vouchers, "SAVE10", 99.99)

    assert result == (89.99, "Voucher applied")


def test_apply_percentage_voucher_with_max_discount():
    vouchers = {"SAVE20": make_voucher(value=20, max_discount=15)}

    result = apply_voucher(vouchers, "SAVE20", 200)

    assert result == (185.0, "Voucher applied")


def test_apply_percentage_voucher_below_max_discount():
    vouchers = {"SAVE10": make_voucher(value=10, max_discount=50)}

    result = apply_voucher(vouchers, "SAVE10", 100)

    assert result == (90.0, "Voucher applied")


def test_apply_fixed_amount_voucher():
    vouchers = {
        "FLAT20": make_voucher(
            voucher_type="fixed",
            value=20,
        )
    }

    result = apply_voucher(vouchers, "FLAT20", 100)

    assert result == (80.0, "Voucher applied")
    assert vouchers["FLAT20"]["used_count"] == 1


def test_fixed_discount_cannot_make_total_negative():
    vouchers = {
        "FLAT150": make_voucher(
            voucher_type="fixed",
            value=150,
        )
    }

    result = apply_voucher(vouchers, "FLAT150", 100)

    assert result == (0, "Voucher applied")


def test_percentage_discount_cannot_make_total_negative():
    vouchers = {"SAVE150": make_voucher(value=150)}

    result = apply_voucher(vouchers, "SAVE150", 100)

    assert result == (0, "Voucher applied")


def test_invalid_voucher_code():
    vouchers = {"SAVE10": make_voucher()}

    result = apply_voucher(vouchers, "UNKNOWN", 100)

    assert result == (None, "Invalid voucher")
    assert vouchers["SAVE10"]["used_count"] == 0


def test_empty_voucher_code():
    vouchers = {"SAVE10": make_voucher()}

    result = apply_voucher(vouchers, "", 100)

    assert result == (None, "Invalid voucher")


def test_expired_voucher():
    vouchers = {"EXPIRED": make_voucher(active=False)}

    result = apply_voucher(vouchers, "EXPIRED", 100)

    assert result == (None, "Voucher expired")
    assert vouchers["EXPIRED"]["used_count"] == 0


def test_voucher_at_usage_limit():
    vouchers = {
        "LIMITED": make_voucher(max_uses=5, used_count=5)
    }

    result = apply_voucher(vouchers, "LIMITED", 100)

    assert result == (None, "Voucher limit reached")
    assert vouchers["LIMITED"]["used_count"] == 5


def test_voucher_over_usage_limit():
    vouchers = {
        "LIMITED": make_voucher(max_uses=5, used_count=6)
    }

    result = apply_voucher(vouchers, "LIMITED", 100)

    assert result == (None, "Voucher limit reached")


def test_voucher_with_zero_max_uses_has_no_usage_limit():
    vouchers = {
        "UNLIMITED": make_voucher(max_uses=0, used_count=100)
    }

    result = apply_voucher(vouchers, "UNLIMITED", 100)

    assert result == (90.0, "Voucher applied")
    assert vouchers["UNLIMITED"]["used_count"] == 101


def test_voucher_with_none_max_uses_has_no_usage_limit():
    vouchers = {
        "UNLIMITED": make_voucher(max_uses=None, used_count=0)
    }

    result = apply_voucher(vouchers, "UNLIMITED", 100)

    assert result == (90.0, "Voucher applied")


def test_subtotal_below_minimum_order():
    vouchers = {
        "MINORDER": make_voucher(min_order=100)
    }

    result = apply_voucher(vouchers, "MINORDER", 99.99)

    assert result == (None, "Minimum order 100 required")
    assert vouchers["MINORDER"]["used_count"] == 0


def test_subtotal_equal_to_minimum_order():
    vouchers = {
        "MINORDER": make_voucher(min_order=100, value=10)
    }

    result = apply_voucher(vouchers, "MINORDER", 100)

    assert result == (90.0, "Voucher applied")


def test_subtotal_above_minimum_order():
    vouchers = {
        "MINORDER": make_voucher(min_order=100, value=10)
    }

    result = apply_voucher(vouchers, "MINORDER", 150)

    assert result == (135.0, "Voucher applied")


def test_zero_subtotal_with_zero_minimum_order():
    vouchers = {
        "ZERO": make_voucher(min_order=0, value=10)
    }

    result = apply_voucher(vouchers, "ZERO", 0)

    assert result == (0, "Voucher applied")
    assert vouchers["ZERO"]["used_count"] == 1


def test_zero_percent_discount():
    vouchers = {"ZERO": make_voucher(value=0)}

    result = apply_voucher(vouchers, "ZERO", 100)

    assert result == (100, "Voucher applied")


def test_zero_fixed_discount():
    vouchers = {
        "ZERO": make_voucher(
            voucher_type="fixed",
            value=0,
        )
    }

    result = apply_voucher(vouchers, "ZERO", 100)

    assert result == (100, "Voucher applied")


def test_zero_max_discount_means_no_discount_cap():
    vouchers = {
        "SAVE20": make_voucher(value=20, max_discount=0)
    }

    result = apply_voucher(vouchers, "SAVE20", 100)

    assert result == (80.0, "Voucher applied")


def test_negative_percentage_value():
    vouchers = {"NEGATIVE": make_voucher(value=-10)}

    result = apply_voucher(vouchers, "NEGATIVE", 100)

    assert result == (110.0, "Voucher applied")


def test_negative_fixed_discount_value():
    vouchers = {
        "NEGATIVE": make_voucher(
            voucher_type="fixed",
            value=-10,
        )
    }

    result = apply_voucher(vouchers, "NEGATIVE", 100)

    assert result == (110.0, "Voucher applied")


def test_unknown_voucher_type_uses_fixed_discount():
    vouchers = {
        "CUSTOM": make_voucher(
            voucher_type="unknown",
            value=25,
        )
    }

    result = apply_voucher(vouchers, "CUSTOM", 100)

    assert result == (75.0, "Voucher applied")


def test_discount_result_is_rounded_to_two_decimal_places():
    vouchers = {"SAVE15": make_voucher(value=15)}

    result = apply_voucher(vouchers, "SAVE15", 99.99)

    assert result == (84.99, "Voucher applied")


def test_usage_count_increments_once_per_successful_application():
    vouchers = {"SAVE10": make_voucher(used_count=2)}

    apply_voucher(vouchers, "SAVE10", 100)

    assert vouchers["SAVE10"]["used_count"] == 3


def test_usage_count_does_not_increment_for_invalid_voucher():
    vouchers = {"SAVE10": make_voucher(used_count=2)}

    apply_voucher(vouchers, "UNKNOWN", 100)

    assert vouchers["SAVE10"]["used_count"] == 2


def test_usage_count_does_not_increment_for_expired_voucher():
    vouchers = {
        "EXPIRED": make_voucher(active=False, used_count=2)
    }

    apply_voucher(vouchers, "EXPIRED", 100)

    assert vouchers["EXPIRED"]["used_count"] == 2


def test_usage_count_does_not_increment_when_limit_reached():
    vouchers = {
        "LIMITED": make_voucher(max_uses=2, used_count=2)
    }

    apply_voucher(vouchers, "LIMITED", 100)

    assert vouchers["LIMITED"]["used_count"] == 2


def test_usage_count_does_not_increment_below_minimum_order():
    vouchers = {
        "MINORDER": make_voucher(min_order=200, used_count=2)
    }

    apply_voucher(vouchers, "MINORDER", 100)

    assert vouchers["MINORDER"]["used_count"] == 2


def test_multiple_vouchers_are_independent():
    vouchers = {
        "SAVE10": make_voucher(value=10),
        "SAVE20": make_voucher(value=20),
    }

    result = apply_voucher(vouchers, "SAVE10", 100)

    assert result == (90.0, "Voucher applied")
    assert vouchers["SAVE10"]["used_count"] == 1
    assert vouchers["SAVE20"]["used_count"] == 0


def test_missing_voucher_fields_raise_key_error():
    vouchers = {"INCOMPLETE": {"active": True}}

    with pytest.raises(KeyError):
        apply_voucher(vouchers, "INCOMPLETE", 100)


def test_none_vouchers_raise_type_error():
    with pytest.raises(TypeError):
        apply_voucher(None, "SAVE10", 100)


def test_none_code_with_empty_vouchers_returns_invalid_voucher():
    result = apply_voucher({}, None, 100)

    assert result == (None, "Invalid voucher")


def test_none_subtotal_raises_type_error():
    vouchers = {"SAVE10": make_voucher()}

    with pytest.raises(TypeError):
        apply_voucher(vouchers, "SAVE10", None)
