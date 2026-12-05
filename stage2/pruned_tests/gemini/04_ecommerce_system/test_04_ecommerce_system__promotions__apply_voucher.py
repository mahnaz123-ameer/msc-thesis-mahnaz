import pytest

from promotions import apply_voucher


def _make_voucher(
    v_type="percent",
    value=10.0,
    active=True,
    min_order=0.0,
    max_uses=None,
    used_count=0,
    max_discount=None,
):
    return {
        "type": v_type,
        "value": value,
        "active": active,
        "min_order": min_order,
        "max_uses": max_uses,
        "used_count": used_count,
        "max_discount": max_discount,
    }


def test_apply_percent_voucher_normal_and_capped():
    vouchers = {
        "SAVE10": _make_voucher(v_type="percent", value=10, max_discount=50.0, used_count=1),
        "SAVE20CAP": _make_voucher(v_type="percent", value=20, max_discount=25.0),
    }

    total1, msg1 = apply_voucher(vouchers, "SAVE10", 200.0)
    assert total1 == 180.0
    assert msg1 == "Voucher applied"
    assert vouchers["SAVE10"]["used_count"] == 2

    total2, msg2 = apply_voucher(vouchers, "SAVE20CAP", 300.0)
    assert total2 == 275.0
    assert msg2 == "Voucher applied"
    assert vouchers["SAVE20CAP"]["used_count"] == 1


def test_apply_fixed_voucher_and_floors_total_at_zero():
    vouchers = {
        "FLAT30": _make_voucher(v_type="fixed", value=30.0),
        "BIG100": _make_voucher(v_type="fixed", value=100.0),
    }

    total1, msg1 = apply_voucher(vouchers, "FLAT30", 80.0)
    assert total1 == 50.0
    assert msg1 == "Voucher applied"

    total2, msg2 = apply_voucher(vouchers, "BIG100", 40.0)
    assert total2 == 0
    assert msg2 == "Voucher applied"


def test_boundary_min_order_and_max_uses():
    vouchers = {
        "MIN100": _make_voucher(v_type="fixed", value=10.0, min_order=100.0, max_uses=2, used_count=1),
    }

    total, msg = apply_voucher(vouchers, "MIN100", 100.0)
    assert total == 90.0
    assert msg == "Voucher applied"
    assert vouchers["MIN100"]["used_count"] == 2


def test_invalid_or_inactive_or_exhausted_vouchers():
    vouchers = {
        "EXPIRED": _make_voucher(active=False),
        "MAXED": _make_voucher(max_uses=3, used_count=3),
        "MINFAIL": _make_voucher(min_order=150.0),
    }

    t_inv, m_inv = apply_voucher(vouchers, "NOPE", 200.0)
    assert t_inv is None
    assert m_inv == "Invalid voucher"

    t_exp, m_exp = apply_voucher(vouchers, "EXPIRED", 200.0)
    assert t_exp is None
    assert m_exp == "Voucher expired"
    assert vouchers["EXPIRED"]["used_count"] == 0

    t_max, m_max = apply_voucher(vouchers, "MAXED", 200.0)
    assert t_max is None
    assert m_max == "Voucher limit reached"
    assert vouchers["MAXED"]["used_count"] == 3

    t_min, m_min = apply_voucher(vouchers, "MINFAIL", 149.99)
    assert t_min is None
    assert m_min == "Minimum order 150.0 required"
    assert vouchers["MINFAIL"]["used_count"] == 0


def test_invalid_inputs_raise_expected_exceptions():
    vouchers = {"OK": _make_voucher(min_order=10.0)}

    with pytest.raises(TypeError):
        apply_voucher(vouchers, "OK", None)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        apply_voucher(vouchers, ["unhashable"], 50.0)  # type: ignore[arg-type]

    malformed = {"BAD": {"active": True}}
    with pytest.raises(KeyError):
        apply_voucher(malformed, "BAD", 50.0)
