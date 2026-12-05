import copy

import pytest

from rating import get_unrated_rides


# ---------- Helpers ----------

def ride(rider_id="U1", driver_id="D1", status="completed", **extra):
    record = {"rider_id": rider_id, "driver_id": driver_id, "status": status}
    record.update(extra)
    return record


def rating(ride_id, from_id, to_id=None, score=5, **extra):
    record = {"ride_id": ride_id, "from_id": from_id, "to_id": to_id, "score": score}
    record.update(extra)
    return record


def make_rides():
    return {
        "R1": ride("U1", "D1", "completed"),
        "R2": ride("U1", "D2", "completed"),
        "R3": ride("U1", "D1", "cancelled"),
        "R4": ride("U1", "D1", "ongoing"),
        "R5": ride("U2", "D1", "completed"),
        "R6": ride("U2", "D2", "completed"),
    }


def make_ratings():
    return {
        "T1": rating("R1", "U1", "D1"),   # U1 rated R1 as rider
        "T2": rating("R5", "D1", "U2"),   # D1 rated R5 as driver
        "T3": rating("R2", "D2", "U1"),   # D2 rated U1 on R2
    }


# ---------- Normal cases: rider ----------

def test_rider_unrated_completed_rides():
    assert get_unrated_rides(make_rides(), make_ratings(), "U1") == {"R2"}


def test_rider_with_no_ratings_gets_all_completed_rides():
    assert get_unrated_rides(make_rides(), {}, "U1") == {"R1", "R2"}


def test_rider_with_all_rides_rated_gets_empty_set():
    ratings = make_ratings()
    ratings["T4"] = rating("R2", "U1", "D2")
    assert get_unrated_rides(make_rides(), ratings, "U1") == set()


def test_second_rider():
    assert get_unrated_rides(make_rides(), make_ratings(), "U2") == {"R5", "R6"}


def test_default_user_type_is_rider():
    assert get_unrated_rides(make_rides(), make_ratings(), "U1") == \
        get_unrated_rides(make_rides(), make_ratings(), "U1", "rider")


def test_returns_a_set():
    result = get_unrated_rides(make_rides(), make_ratings(), "U1")
    assert isinstance(result, set)


# ---------- Normal cases: driver ----------

def test_driver_unrated_completed_rides():
    assert get_unrated_rides(make_rides(), make_ratings(), "D1", "driver") == {"R1"}


def test_second_driver_unrated_rides():
    assert get_unrated_rides(make_rides(), make_ratings(), "D2", "driver") == {"R6"}


def test_driver_with_no_ratings_gets_all_completed_rides():
    assert get_unrated_rides(make_rides(), {}, "D1", "driver") == {"R1", "R5"}


def test_user_type_keyword_argument():
    assert get_unrated_rides(make_rides(), {}, "D2", user_type="driver") == {"R2", "R6"}


def test_any_non_rider_type_uses_driver_path():
    assert get_unrated_rides(make_rides(), {}, "D1", "admin") == {"R1", "R5"}


def test_user_type_is_case_sensitive():
    assert get_unrated_rides(make_rides(), {}, "D1", "Rider") == {"R1", "R5"}
    assert get_unrated_rides(make_rides(), {}, "U1", "Rider") == set()


def test_rider_id_not_matched_in_driver_mode():
    assert get_unrated_rides(make_rides(), {}, "U1", "driver") == set()


def test_driver_id_not_matched_in_rider_mode():
    assert get_unrated_rides(make_rides(), {}, "D1", "rider") == set()


# ---------- Status handling ----------

@pytest.mark.parametrize("status", ["cancelled", "ongoing", "requested", "Completed", "COMPLETED", ""])
def test_non_completed_status_is_excluded(status):
    rides = {"R1": ride(status=status)}
    assert get_unrated_rides(rides, {}, "U1") == set()


def test_only_completed_rides_are_returned():
    result = get_unrated_rides(make_rides(), {}, "U1")
    assert "R3" not in result
    assert "R4" not in result


# ---------- Rating matching ----------

def test_ratings_from_other_users_do_not_count():
    ratings = {"T1": rating("R1", "D1", "U1"), "T2": rating("R2", "U9")}
    assert get_unrated_rides(make_rides(), ratings, "U1") == {"R1", "R2"}


def test_rating_by_user_for_other_ride_is_ignored():
    ratings = {"T1": rating("R99", "U1")}
    assert get_unrated_rides(make_rides(), ratings, "U1") == {"R1", "R2"}


def test_rating_for_non_completed_ride_has_no_effect():
    ratings = {"T1": rating("R3", "U1")}
    assert get_unrated_rides(make_rides(), ratings, "U1") == {"R1", "R2"}


def test_duplicate_ratings_for_same_ride():
    ratings = {"T1": rating("R1", "U1"), "T2": rating("R1", "U1")}
    assert get_unrated_rides(make_rides(), ratings, "U1") == {"R2"}


def test_rating_matches_on_from_id_regardless_of_role():
    # A rating given by D1 marks the ride as rated for D1 in driver mode
    ratings = {"T1": rating("R1", "D1")}
    assert get_unrated_rides(make_rides(), ratings, "D1", "driver") == {"R5"}


def test_user_ids_must_match_exactly():
    rides = {"R1": ride(rider_id="U1")}
    assert get_unrated_rides(rides, {}, "u1") == set()


def test_user_id_type_must_match():
    rides = {"R1": ride(rider_id=101)}
    assert get_unrated_rides(rides, {}, 101) == {"R1"}
    assert get_unrated_rides(rides, {}, "101") == set()


def test_ride_id_type_must_match_rating():
    rides = {1: ride(), 2: ride()}
    ratings = {"T1": rating("1", "U1"), "T2": rating(2, "U1")}
    assert get_unrated_rides(rides, ratings, "U1") == {1}


def test_extra_fields_are_ignored():
    rides = {"R1": ride(fare=250, distance=8.2)}
    ratings = {"T1": rating("R9", "U1", comment="great")}
    assert get_unrated_rides(rides, ratings, "U1") == {"R1"}


# ---------- Edge cases ----------

def test_empty_rides_returns_empty_set():
    assert get_unrated_rides({}, make_ratings(), "U1") == set()


def test_empty_rides_and_ratings_returns_empty_set():
    assert get_unrated_rides({}, {}, "U1") == set()


def test_unknown_user_returns_empty_set():
    assert get_unrated_rides(make_rides(), make_ratings(), "NOBODY") == set()


def test_user_who_is_both_rider_and_driver():
    rides = {
        "R1": ride(rider_id="X", driver_id="D1"),
        "R2": ride(rider_id="U1", driver_id="X"),
    }
    assert get_unrated_rides(rides, {}, "X", "rider") == {"R1"}
    assert get_unrated_rides(rides, {}, "X", "driver") == {"R2"}


def test_large_number_of_rides():
    rides = {f"R{i}": ride() for i in range(100)}
    ratings = {f"T{i}": rating(f"R{i}", "U1") for i in range(0, 100, 2)}
    result = get_unrated_rides(rides, ratings, "U1")
    assert result == {f"R{i}" for i in range(1, 100, 2)}


def test_does_not_modify_inputs():
    rides, ratings = make_rides(), make_ratings()
    rides_before, ratings_before = copy.deepcopy(rides), copy.deepcopy(ratings)
    get_unrated_rides(rides, ratings, "U1")
    get_unrated_rides(rides, ratings, "D1", "driver")
    assert rides == rides_before
    assert ratings == ratings_before


def test_status_not_accessed_when_user_differs():
    rides = {"R1": {"rider_id": "U2", "driver_id": "D1"}}
    assert get_unrated_rides(rides, {}, "U1") == set()


def test_driver_mode_does_not_need_rider_id():
    rides = {"R1": {"driver_id": "D1", "status": "completed"}}
    assert get_unrated_rides(rides, {}, "D1", "driver") == {"R1"}


def test_rider_mode_does_not_need_driver_id():
    rides = {"R1": {"rider_id": "U1", "status": "completed"}}
    assert get_unrated_rides(rides, {}, "U1") == {"R1"}


def test_ride_id_not_accessed_for_other_users_ratings():
    ratings = {"T1": {"from_id": "U9"}}
    assert get_unrated_rides(make_rides(), ratings, "U1") == {"R1", "R2"}


# ---------- Invalid inputs ----------

def test_none_rides_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_unrated_rides(None, {}, "U1")


def test_none_ratings_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_unrated_rides(make_rides(), None, "U1")


def test_list_rides_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_unrated_rides([ride()], {}, "U1")


def test_list_ratings_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_unrated_rides(make_rides(), [rating("R1", "U1")], "U1")


def test_ride_missing_rider_id_raises_key_error_in_rider_mode():
    rides = {"R1": {"driver_id": "D1", "status": "completed"}}
    with pytest.raises(KeyError):
        get_unrated_rides(rides, {}, "U1")


def test_ride_missing_driver_id_raises_key_error_in_driver_mode():
    rides = {"R1": {"rider_id": "U1", "status": "completed"}}
    with pytest.raises(KeyError):
        get_unrated_rides(rides, {}, "D1", "driver")


def test_ride_missing_status_raises_key_error_when_user_matches():
    rides = {"R1": {"rider_id": "U1", "driver_id": "D1"}}
    with pytest.raises(KeyError):
        get_unrated_rides(rides, {}, "U1")


def test_rating_missing_from_id_raises_key_error():
    ratings = {"T1": {"ride_id": "R1"}}
    with pytest.raises(KeyError):
        get_unrated_rides(make_rides(), ratings, "U1")


def test_rating_missing_ride_id_raises_key_error_when_from_user():
    ratings = {"T1": {"from_id": "U1"}}
    with pytest.raises(KeyError):
        get_unrated_rides(make_rides(), ratings, "U1")


def test_none_ride_record_raises_type_error():
    with pytest.raises(TypeError):
        get_unrated_rides({"R1": None}, {}, "U1")


def test_none_rating_record_raises_type_error():
    with pytest.raises(TypeError):
        get_unrated_rides(make_rides(), {"T1": None}, "U1")


def test_unhashable_rated_ride_id_raises_type_error():
    ratings = {"T1": rating(["R1"], "U1")}
    with pytest.raises(TypeError):
        get_unrated_rides(make_rides(), ratings, "U1")


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "user_id, user_type, expected",
    [
        ("U1", "rider", {"R2"}),
        ("U2", "rider", {"R5", "R6"}),
        ("D1", "driver", {"R1"}),
        ("D2", "driver", {"R6"}),
        ("U1", "driver", set()),
        ("D1", "rider", set()),
        ("ZZ", "rider", set()),
        ("ZZ", "driver", set()),
    ],
)
def test_unrated_table(user_id, user_type, expected):
    assert get_unrated_rides(make_rides(), make_ratings(), user_id, user_type) == expected
