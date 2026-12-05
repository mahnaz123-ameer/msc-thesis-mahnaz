from unittest.mock import patch
import pytest
from appointment import calculate_doctor_utilization


def test_calculate_doctor_utilization_normal():
    with patch("appointment.count_appointments_by_doctor", return_value=3):
        result = calculate_doctor_utilization([], "doc_123", 10)
        assert result == 30.0


def test_calculate_doctor_utilization_full():
    with patch("appointment.count_appointments_by_doctor", return_value=8):
        result = calculate_doctor_utilization([], "doc_123", 8)
        assert result == 100.0


def test_calculate_doctor_utilization_zero_booked():
    with patch("appointment.count_appointments_by_doctor", return_value=0):
        result = calculate_doctor_utilization([], "doc_123", 5)
        assert result == 0.0


def test_calculate_doctor_utilization_rounding():
    with patch("appointment.count_appointments_by_doctor", return_value=1):
        result = calculate_doctor_utilization([], "doc_123", 3)
        # 1 / 3 * 100 = 33.333... should round to 33.33
        assert result == 33.33


def test_calculate_doctor_utilization_zero_total_slots():
    # Should handle total_slots <= 0 gracefully by returning 0.0 without calling count
    with patch("appointment.count_appointments_by_doctor") as mock_count:
        result = calculate_doctor_utilization([], "doc_123", 0)
        assert result == 0.0
        mock_count.assert_not_called()


def test_calculate_doctor_utilization_negative_total_slots():
    with patch("appointment.count_appointments_by_doctor") as mock_count:
        result = calculate_doctor_utilization([], "doc_123", -5)
        assert result == 0.0
        mock_count.assert_not_called()
