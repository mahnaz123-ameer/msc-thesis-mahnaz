import pytest
from ward import calculate_hospital_occupancy_rate


# Mocking the dependent functions since they are called inside calculate_hospital_occupancy_rate
# but are part of the 'ward' module. We patch them to control their return values.
@pytest.fixture(autouse=True)
def mock_ward_dependencies(monkeypatch):
    # These will be overridden in specific tests as needed, 
    # but we define default behaviors or let tests monkeypatch them directly.
    pass


def test_normal_occupancy_rate(monkeypatch):
    monkeypatch.setattr("ward.calculate_total_hospital_capacity", lambda wards: 200)
    monkeypatch.setattr("ward.calculate_total_occupied_beds", lambda wards: 150)
    
    result = calculate_hospital_occupancy_rate([{"capacity": 100}, {"capacity": 100}])
    assert result == 75.0


def test_zero_capacity(monkeypatch):
    monkeypatch.setattr("ward.calculate_total_hospital_capacity", lambda wards: 0)
    # calculate_total_occupied_beds shouldn't even be called if total == 0, 
    # but we can set it to return 0 just in case.
    monkeypatch.setattr("ward.calculate_total_occupied_beds", lambda wards: 0)

    result = calculate_hospital_occupancy_rate([])
    assert result == 0.0


def test_zero_occupancy(monkeypatch):
    monkeypatch.setattr("ward.calculate_total_hospital_capacity", lambda wards: 100)
    monkeypatch.setattr("ward.calculate_total_occupied_beds", lambda wards: 0)

    result = calculate_hospital_occupancy_rate([{"capacity": 100}])
    assert result == 0.0


def test_full_occupancy(monkeypatch):
    monkeypatch.setattr("ward.calculate_total_hospital_capacity", lambda wards: 50)
    monkeypatch.setattr("ward.calculate_total_occupied_beds", lambda wards: 50)

    result = calculate_hospital_occupancy_rate([{"capacity": 50}])
    assert result == 100.0


def test_rounding_occupancy_rate(monkeypatch):
    # 33 occupied out of 300 capacity = 11.0f% -> 11.0%
    # Let's use a number that produces a repeating decimal: 1 out of 3 = 33.3333...%
    monkeypatch.setattr("ward.calculate_total_hospital_capacity", lambda wards: 3)
    monkeypatch.setattr("ward.calculate_total_occupied_beds", lambda wards: 1)

    result = calculate_hospital_occupancy_rate([{"capacity": 3}])
    assert result == 33.33


def test_invalid_occupied_greater_than_total(monkeypatch):
    # Edge/Invalid case where occupied beds exceed total capacity
    monkeypatch.setattr("ward.calculate_total_hospital_capacity", lambda wards: 100)
    monkeypatch.setattr("ward.calculate_total_occupied_beds", lambda wards: 120)

    result = calculate_hospital_occupancy_rate([{"capacity": 100}])
    assert result == 120.0
