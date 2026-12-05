import pytest
from billing import calculate_consultation_fee


@pytest.mark.parametrize("doctor_type, fee", [
    ("general", 500),
    ("specialist", 1500),
    ("senior_specialist", 3000),
    ("professor", 5000),
])
def test_base_fee_default_duration(doctor_type, fee):
    assert calculate_consultation_fee(doctor_type) == fee


def test_exactly_30_minutes_is_base_fee():
    assert calculate_consultation_fee("general", 30) == 500


def test_short_consultation_is_base_fee():
    assert calculate_consultation_fee("specialist", 10) == 1500


def test_zero_duration_is_base_fee():
    assert calculate_consultation_fee("general", 0) == 500


def test_under_15_extra_minutes_no_extra_charge():
    assert calculate_consultation_fee("general", 44) == 500


def test_45_minutes_adds_one_block():
    assert calculate_consultation_fee("general", 45) == 625


def test_60_minutes_specialist():
    assert calculate_consultation_fee("specialist", 60) == 2250


def test_90_minutes_professor():
    # 60 extra minutes -> 4 blocks of 25% each -> double base
    assert calculate_consultation_fee("professor", 90) == 10000


def test_partial_block_is_floored():
    assert calculate_consultation_fee("senior_specialist", 59) == 3750


def test_unknown_doctor_type_returns_none():
    assert calculate_consultation_fee("surgeon") is None


def test_doctor_type_case_sensitive():
    assert calculate_consultation_fee("General") is None


def test_none_doctor_type_returns_none():
    assert calculate_consultation_fee(None) is None


def test_unknown_type_with_duration_returns_none():
    assert calculate_consultation_fee("nurse", 60) is None


def test_string_duration_raises_type_error():
    with pytest.raises(TypeError):
        calculate_consultation_fee("general", "60")
