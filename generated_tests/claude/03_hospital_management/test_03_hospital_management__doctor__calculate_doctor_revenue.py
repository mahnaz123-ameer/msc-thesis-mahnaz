import pytest
from doctor import calculate_doctor_revenue


@pytest.fixture
def doctors():
    return {
        "D1": {"name": "Dr. Ali", "specialization": "Cardiology", "consultation_fee": 2000, "active": True, "patients_seen": 0},
        "D2": {"name": "Dr. Sara", "specialization": "Pediatrics", "consultation_fee": 1500.5, "active": True, "patients_seen": 0},
        "D3": {"name": "Dr. Free", "specialization": "General", "consultation_fee": 0, "active": True, "patients_seen": 0},
    }


def test_revenue_normal_case(doctors):
    assert calculate_doctor_revenue(doctors, "D1", 10) == 20000


def test_revenue_single_patient(doctors):
    assert calculate_doctor_revenue(doctors, "D1", 1) == 2000


def test_revenue_float_fee(doctors):
    assert calculate_doctor_revenue(doctors, "D2", 2) == pytest.approx(3001.0)


def test_revenue_zero_patients(doctors):
    assert calculate_doctor_revenue(doctors, "D1", 0) == 0


def test_revenue_zero_fee(doctors):
    assert calculate_doctor_revenue(doctors, "D3", 50) == 0


def test_revenue_large_number_of_patients(doctors):
    assert calculate_doctor_revenue(doctors, "D1", 1_000_000) == 2_000_000_000


def test_revenue_negative_patients_not_validated(doctors):
    assert calculate_doctor_revenue(doctors, "D1", -2) == -4000


def test_revenue_unknown_doctor_returns_none(doctors):
    assert calculate_doctor_revenue(doctors, "D99", 10) is None


def test_revenue_empty_doctors_returns_none():
    assert calculate_doctor_revenue({}, "D1", 10) is None


def test_revenue_none_doctor_id_returns_none(doctors):
    assert calculate_doctor_revenue(doctors, None, 10) is None


def test_revenue_does_not_modify_doctors(doctors):
    before = {k: dict(v) for k, v in doctors.items()}
    calculate_doctor_revenue(doctors, "D1", 5)
    assert doctors == before


def test_revenue_none_patients_raises_type_error(doctors):
    with pytest.raises(TypeError):
        calculate_doctor_revenue(doctors, "D1", None)


def test_revenue_missing_fee_key_raises_key_error():
    doctors = {"D1": {"name": "Dr. X"}}
    with pytest.raises(KeyError):
        calculate_doctor_revenue(doctors, "D1", 3)
