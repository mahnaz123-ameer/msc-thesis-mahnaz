import pytest
from driver import register_driver


def test_register_driver_success():
    drivers = {}
    success, message = register_driver(
        drivers=drivers,
        driver_id="D123",
        name="Alice Smith",
        phone="555-0199",
        vehicle_type="Sedan",
        vehicle_number="XYZ-9999",
        license_number="LIC-12345"
    )

    assert success is True
    assert message == "Driver registered"
    assert "D123" in drivers

    driver = drivers["D123"]
    assert driver["name"] == "Alice Smith"
    assert driver["phone"] == "555-0199"
    assert driver["vehicle_type"] == "Sedan"
    assert driver["vehicle_number"] == "XYZ-9999"
    assert driver["license_number"] == "LIC-12345"
    assert driver["verified"] is False
    assert driver["active"] is False
    assert driver["online"] is False
    assert driver["total_earnings"] == 0
    assert driver["total_rides"] == 0
    assert driver["rating"] == []
    assert driver["balance"] == 0


def test_register_driver_duplicate_id():
    drivers = {
        "D123": {
            "name": "Existing Driver",
            "phone": "555-0000",
            "vehicle_type": "SUV",
            "vehicle_number": "ABC-1111",
            "license_number": "LIC-00000",
            "verified": True,
            "active": True,
            "online": True,
            "total_earnings": 100,
            "total_rides": 5,
            "rating": [5, 4],
            "balance": 50
        }
    }

    success, message = register_driver(
        drivers=drivers,
        driver_id="D123",
        name="Bob Jones",
        phone="555-0200",
        vehicle_type="Sedan",
        vehicle_number="XYZ-8888",
        license_number="LIC-99999"
    )

    assert success is False
    assert message == "Driver ID already exists"
    # Ensure existing driver data was not mutated
    assert drivers["D123"]["name"] == "Existing Driver"


def test_register_driver_empty_dictionary():
    drivers = {}
    success, message = register_driver(
        drivers=drivers,
        driver_id="D001",
        name="Charlie Brown",
        phone="555-3333",
        vehicle_type="Hatchback",
        vehicle_number="CAR-123",
        license_number="LIC-111"
    )

    assert success is True
    assert message == "Driver registered"
    assert len(drivers) == 1
    assert drivers["D001"]["name"] == "Charlie Brown"


def test_register_driver_multiple_drivers():
    drivers = {
        "D001": {
            "name": "Existing",
            "phone": "555-1111",
            "vehicle_type": "Sedan",
            "vehicle_number": "V-1",
            "license_number": "L-1",
            "verified": False,
            "active": False,
            "online": False,
            "total_earnings": 0,
            "total_rides": 0,
            "rating": [],
            "balance": 0
        }
    }

    success, message = register_driver(
        drivers=drivers,
        driver_id="D002",
        name="New Driver",
        phone="555-2222",
        vehicle_type="SUV",
        vehicle_number="V-2",
        license_number="L-2"
    )

    assert success is True
    assert message == "Driver registered"
    assert len(drivers) == 2
    assert "D001" in drivers
    assert "D002" in drivers
