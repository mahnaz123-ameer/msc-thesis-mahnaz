import pytest
from fees import get_defaulters


@pytest.fixture
def payments():
    return {
        "S1": {"2024-1": 50000},
        "S2": {"2024-1": 20000},
        "S3": {"2023-2": 50000},
    }


def test_partial_payer_is_defaulter(payments):
    assert get_defaulters(payments, ["S2"], "2024-1", 50000) == [("S2", 20000, 30000)]


def test_full_payer_not_defaulter(payments):
    assert get_defaulters(payments, ["S1"], "2024-1", 50000) == []


def test_overpayment_not_defaulter(payments):
    assert get_defaulters(payments, ["S1"], "2024-1", 40000) == []


def test_paid_other_semester_only(payments):
    assert get_defaulters(payments, ["S3"], "2024-1", 50000) == [("S3", 0, 50000)]


def test_student_with_no_payments(payments):
    assert get_defaulters(payments, ["S9"], "2024-1", 1000) == [("S9", 0, 1000)]


def test_mixed_students_order_preserved(payments):
    result = get_defaulters(payments, ["S3", "S1", "S2", "S4"], "2024-1", 50000)
    assert result == [("S3", 0, 50000), ("S2", 20000, 30000), ("S4", 0, 50000)]


def test_empty_students_list(payments):
    assert get_defaulters(payments, [], "2024-1", 50000) == []


def test_empty_payments_all_default():
    assert get_defaulters({}, ["A", "B"], "2024-1", 100) == [("A", 0, 100), ("B", 0, 100)]


def test_zero_required_amount_no_defaulters(payments):
    assert get_defaulters(payments, ["S1", "S9"], "2024-1", 0) == []


def test_students_as_dict_iterates_keys(payments):
    students = {"S1": {"name": "A"}, "S2": {"name": "B"}}
    assert get_defaulters(payments, students, "2024-1", 50000) == [("S2", 20000, 30000)]


def test_does_not_modify_payments(payments):
    before = {k: dict(v) for k, v in payments.items()}
    get_defaulters(payments, ["S1", "S9"], "2024-1", 50000)
    assert payments == before
    assert "S9" not in payments


def test_float_amounts():
    result = get_defaulters({"S1": {"s": 10.5}}, ["S1"], "s", 20.75)
    assert result[0][0] == "S1"
    assert result[0][1] == 10.5
    assert result[0][2] == pytest.approx(10.25)


def test_none_payments_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_defaulters(None, ["S1"], "2024-1", 100)


def test_none_students_raises_type_error(payments):
    with pytest.raises(TypeError):
        get_defaulters(payments, None, "2024-1", 100)


def test_string_required_amount_raises_type_error(payments):
    with pytest.raises(TypeError):
        get_defaulters(payments, ["S1"], "2024-1", "100")
