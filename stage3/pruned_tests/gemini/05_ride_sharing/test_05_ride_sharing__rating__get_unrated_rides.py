import pytest

from rating import get_unrated_rides


def test_get_unrated_rides_for_rider():
    rides = {
        "R1": {"rider_id": "U1", "driver_id": "D1", "status": "completed"},
        "R2": {"rider_id": "U1", "driver_id": "D2", "status": "completed"},
        "R3": {"rider_id": "U1", "driver_id": "D1", "status": "cancelled"},
        "R4": {"rider_id": "U2", "driver_id": "D1", "status": "completed"},
    }
    ratings = {
        "RT1": {"ride_id": "R1", "from_id": "U1", "score": 5},
    }

    assert get_unrated_rides(rides, ratings, "U1", "rider") == {"R2"}


def test_get_unrated_rides_for_driver():
    rides = {
        "R1": {"rider_id": "U1", "driver_id": "D1", "status": "completed"},
        "R2": {"rider_id": "U2", "driver_id": "D1", "status": "completed"},
        "R3": {"rider_id": "U3", "driver_id": "D1", "status": "in_progress"},
    }
    ratings = {
        "RT1": {"ride_id": "R2", "from_id": "D1", "score": 4},
    }

    assert get_unrated_rides(rides, ratings, "D1", "driver") == {"R1"}


def test_default_user_type_is_rider():
    rides = {
        "R1": {"rider_id": "U1", "driver_id": "D1", "status": "completed"},
        "R2": {"rider_id": "U1", "driver_id": "D2", "status": "completed"},
    }
    ratings = {
        "RT1": {"ride_id": "R1", "from_id": "U1", "score": 5},
    }

    assert get_unrated_rides(rides, ratings, "U1") == {"R2"}


def test_empty_inputs_and_all_rated_edge_cases():
    assert get_unrated_rides({}, {}, "U1", "rider") == set()

    rides = {
        "R1": {"rider_id": "U1", "driver_id": "D1", "status": "completed"},
    }
    ratings = {
        "RT1": {"ride_id": "R1", "from_id": "U1", "score": 5},
    }

    assert get_unrated_rides(rides, ratings, "U1", "rider") == set()


def test_rating_by_other_user_does_not_mark_ride_rated():
    rides = {
        "R1": {"rider_id": "U1", "driver_id": "D1", "status": "completed"},
    }
    ratings = {
        "RT1": {"ride_id": "R1", "from_id": "D1", "score": 5},
    }

    assert get_unrated_rides(rides, ratings, "U1", "rider") == {"R1"}


def test_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(AttributeError):
        get_unrated_rides(None, {}, "U1", "rider")  # type: ignore[arg-type]

    with pytest.raises(AttributeError):
        get_unrated_rides({}, None, "U1", "rider")  # type: ignore[arg-type]

    malformed_rides = {"R1": {"rider_id": "U1", "status": "completed"}}
    with pytest.raises(KeyError):
        get_unrated_rides(malformed_rides, {}, "U1", "driver")
