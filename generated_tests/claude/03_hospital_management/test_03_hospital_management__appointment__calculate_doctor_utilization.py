import pytest
from appointment import calculate_doctor_utilization


@pytest.fixture
def appointments():
    return {
        "A1": {"patient_id": "P1", "doctor_id": "D1", "date": "2024-01-10", "time": "09:00", "status": "scheduled"},
        "A2": {"patient_id": "P2", "doctor_id": "D1", "date": "2024-01-10", "time": "10:00", "status": "scheduled"},
        "A3": {"patient_id": "P3", "doctor_id": "D2", "date": "2024-01-10", "time": "11:00", "status": "scheduled"},
        "A4": {"patient_id": "P4", "doctor_id": "D1", "date": "2024-01-11", "time": "09:00", "status": "scheduled"},
    }


def test_utilization_normal_case(appointments):
    # D1 has 3 appointments out of 10 slots -> 30%
    assert calculate_doctor_utilization(appointments, "D1", 10) == 30.0


def test_utilization_other_doctor(appointments):
    # D2 has 1 appointment out of 4 slots -> 25%
    assert calculate_doctor_utilization(appointments, "D2", 4) == 25.0


def test_utilization_is_rounded_to_two_decimals(appointments):
    # 3 / 7 * 100 = 42.857... -> 42.86
    assert calculate_doctor_utilization(appointments, "D1", 7) == 42.86


def test_utilization_full_capacity(appointments):
    assert calculate_doctor_utilization(appointments, "D1", 3) == 100.0


def test_utilization_overbooked_exceeds_100(appointments):
    assert calculate_doctor_utilization(appointments, "D1", 2) == 150.0


def test_utilization_doctor_with_no_appointments(appointments):
    assert calculate_doctor_utilization(appointments, "D99", 10) == 0.0


def test_utilization_empty_appointments():
    assert calculate_doctor_utilization({}, "D1", 10) == 0.0


def test_utilization_zero_slots_returns_zero(appointments):
    assert calculate_doctor_utilization(appointments, "D1", 0) == 0.0


def test_utilization_negative_slots_returns_zero(appointments):
    assert calculate_doctor_utilization(appointments, "D1", -5) == 0.0


def test_utilization_returns_float(appointments):
    result = calculate_doctor_utilization(appointments, "D1", 10)
    assert isinstance(result, float)


def test_utilization_zero_slots_returns_float_type(appointments):
    result = calculate_doctor_utilization(appointments, "D1", 0)
    assert isinstance(result, float)


def test_utilization_does_not_modify_appointments(appointments):
    before = {k: dict(v) for k, v in appointments.items()}
    calculate_doctor_utilization(appointments, "D1", 10)
    assert appointments == before


def test_utilization_none_slots_raises_type_error(appointments):
    with pytest.raises(TypeError):
        calculate_doctor_utilization(appointments, "D1", None)


def test_utilization_string_slots_raises_type_error(appointments):
    with pytest.raises(TypeError):
        calculate_doctor_utilization(appointments, "D1", "10")
