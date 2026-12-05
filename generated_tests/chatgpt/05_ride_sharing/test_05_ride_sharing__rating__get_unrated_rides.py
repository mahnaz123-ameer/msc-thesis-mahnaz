import pytest
from rating import get_unrated_rides


def make_rides():
    return {
        "ride1": {
            "rider_id": "rider1",
            "driver_id": "driver1",
            "status": "completed",
        },
        "ride2": {
            "rider_id": "rider1",
            "driver_id": "driver2",
            "status": "completed",
        },
        "ride3": {
            "rider_id": "rider2",
            "driver_id": "driver1",
            "status": "completed",
        },
        "ride4": {
            "rider_id": "rider1",
            "driver_id": "driver1",
            "status": "cancelled",
        },
        "ride5": {
            "rider_id": "rider1",
            "driver_id": "driver1",
            "status": "ongoing",
        },
    }


def make_ratings():
    return {
        "rating1": {
            "ride_id": "ride1",
            "from_id": "rider1",
        },
        "rating2": {
            "ride_id": "ride3",
            "from_id": "driver1",
        },
    }


def test_returns_unrated_completed_rides_for_rider():
    rides = make_rides()
    ratings = make_ratings()

    result = get_unrated_rides(rides, ratings, "rider1")

    assert result == {"ride2"}


def test_returns_unrated_completed_rides_for_driver():
    rides = make_rides()
    ratings = make_ratings()

    result = get_unrated_rides(
        rides, ratings, "driver1", user_type="driver"
    )

    assert result == set()


def test_returns_all_completed_rides_when_no_ratings_exist():
    rides = make_rides()

    result = get_unrated_rides(rides, {}, "rider1")

    assert result == {"ride1", "ride2"}


def test_returns_empty_set_when_all_completed_rides_are_rated():
    rides = {
        "ride1": {
            "rider_id": "rider1",
            "driver_id": "driver1",
            "status": "completed",
        },
        "ride2": {
            "rider_id": "rider1",
            "driver_id": "driver2",
            "status": "completed",
        },
    }
    ratings = {
        "rating1": {"ride_id": "ride1", "from_id": "rider1"},
        "rating2": {"ride_id": "ride2", "from_id": "rider1"},
    }

    result = get_unrated_rides(rides, ratings, "rider1")

    assert result == set()


def test_excludes_rides_with_non_completed_status():
    rides = make_rides()

    result = get_unrated_rides(rides, {}, "rider1")

    assert "ride4" not in result
    assert "ride5" not in result


def test_ignores_ratings_from_other_users():
    rides = make_rides()
    ratings = {
        "rating1": {
            "ride_id": "ride1",
            "from_id": "rider2",
        }
    }

    result = get_unrated_rides(rides, ratings, "rider1")

    assert result == {"ride1", "ride2"}


def test_ignores_ratings_for_other_rides():
    rides = make_rides()
    ratings = {
        "rating1": {
            "ride_id": "ride999",
            "from_id": "rider1",
        }
    }

    result = get_unrated_rides(rides, ratings, "rider1")

    assert result == {"ride1", "ride2"}


def test_uses_default_user_type_rider():
    rides = make_rides()

    result = get_unrated_rides(rides, {}, "rider1")

    assert result == {"ride1", "ride2"}


def test_uses_driver_id_for_any_non_rider_user_type():
    rides = make_rides()

    result = get_unrated_rides(
        rides, {}, "driver1", user_type="passenger"
    )

    assert result == {"ride1", "ride3"}


def test_returns_empty_set_when_user_has_no_completed_rides():
    rides = make_rides()

    result = get_unrated_rides(rides, {}, "unknown_user")

    assert result == set()


def test_returns_empty_set_when_rides_are_empty():
    result = get_unrated_rides({}, {}, "rider1")

    assert result == set()


def test_returns_empty_set_when_ratings_cover_all_matching_rides():
    rides = {
        "ride1": {
            "rider_id": "rider1",
            "driver_id": "driver1",
            "status": "completed",
        }
    }
    ratings = {
        "rating1": {
            "ride_id": "ride1",
            "from_id": "rider1",
        }
    }

    assert get_unrated_rides(rides, ratings, "rider1") == set()


def test_returns_set_of_ride_ids():
    rides = make_rides()

    result = get_unrated_rides(rides, {}, "rider1")

    assert isinstance(result, set)


def test_handles_multiple_ratings_from_same_user():
    rides = make_rides()
    ratings = {
        "rating1": {"ride_id": "ride1", "from_id": "rider1"},
        "rating2": {"ride_id": "ride1", "from_id": "rider1"},
    }

    result = get_unrated_rides(rides, ratings, "rider1")

    assert result == {"ride2"}


def test_rating_from_rider_does_not_exclude_ride_for_driver():
    rides = {
        "ride1": {
            "rider_id": "rider1",
            "driver_id": "driver1",
            "status": "completed",
        }
    }
    ratings = {
        "rating1": {
            "ride_id": "ride1",
            "from_id": "rider1",
        }
    }

    result = get_unrated_rides(
        rides, ratings, "driver1", user_type="driver"
    )

    assert result == {"ride1"}


def test_rating_from_driver_does_not_exclude_ride_for_rider():
    rides = {
        "ride1": {
            "rider_id": "rider1",
            "driver_id": "driver1",
            "status": "completed",
        }
    }
    ratings = {
        "rating1": {
            "ride_id": "ride1",
            "from_id": "driver1",
        }
    }

    result = get_unrated_rides(rides, ratings, "rider1")

    assert result == {"ride1"}


def test_does_not_modify_rides_or_ratings():
    rides = make_rides()
    ratings = make_ratings()
    original_rides = {key: value.copy() for key, value in rides.items()}
    original_ratings = {
        key: value.copy() for key, value in ratings.items()
    }

    get_unrated_rides(rides, ratings, "rider1")

    assert rides == original_rides
    assert ratings == original_ratings


def test_handles_empty_ratings_for_driver():
    rides = make_rides()

    result = get_unrated_rides(
        rides, {}, "driver1", user_type="driver"
    )

    assert result == {"ride1", "ride3"}


def test_handles_user_id_none():
    rides = {
        "ride1": {
            "rider_id": None,
            "driver_id": "driver1",
            "status": "completed",
        }
    }

    result = get_unrated_rides(rides, {}, None)

    assert result == {"ride1"}


def test_raises_type_error_when_rides_is_none():
    with pytest.raises(AttributeError):
        get_unrated_rides(None, {}, "rider1")


def test_raises_type_error_when_ratings_is_none():
    with pytest.raises(AttributeError):
        get_unrated_rides({}, None, "rider1")


def test_raises_key_error_when_ride_rider_id_is_missing():
    rides = {
        "ride1": {
            "driver_id": "driver1",
            "status": "completed",
        }
    }

    with pytest.raises(KeyError):
        get_unrated_rides(rides, {}, "rider1")


def test_raises_key_error_when_ride_driver_id_is_missing():
    rides = {
        "ride1": {
            "rider_id": "rider1",
            "status": "completed",
        }
    }

    with pytest.raises(KeyError):
        get_unrated_rides(
            rides, {}, "driver1", user_type="driver"
        )


def test_raises_key_error_when_ride_status_is_missing():
    rides = {
        "ride1": {
            "rider_id": "rider1",
            "driver_id": "driver1",
        }
    }

    with pytest.raises(KeyError):
        get_unrated_rides(rides, {}, "rider1")


def test_raises_key_error_when_rating_from_id_is_missing():
    rides = {}
    ratings = {
        "rating1": {
            "ride_id": "ride1",
        }
    }

    with pytest.raises(KeyError):
        get_unrated_rides(rides, ratings, "rider1")


def test_raises_key_error_when_rating_ride_id_is_missing():
    rides = {}
    ratings = {
        "rating1": {
            "from_id": "rider1",
        }
    }

    with pytest.raises(KeyError):
        get_unrated_rides(rides, ratings, "rider1")


def test_handles_rating_for_ride_not_present_in_rides():
    rides = {
        "ride1": {
            "rider_id": "rider1",
            "driver_id": "driver1",
            "status": "completed",
        }
    }
    ratings = {
        "rating1": {
            "ride_id": "ride999",
            "from_id": "rider1",
        }
    }

    result = get_unrated_rides(rides, ratings, "rider1")

    assert result == {"ride1"}


def test_only_exact_completed_status_is_included():
    rides = {
        "ride1": {
            "rider_id": "rider1",
            "driver_id": "driver1",
            "status": "Completed",
        },
        "ride2": {
            "rider_id": "rider1",
            "driver_id": "driver1",
            "status": "completed",
        },
    }

    result = get_unrated_rides(rides, {}, "rider1")

    assert result == {"ride2"}
