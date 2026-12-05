import pytest
from rating import submit_driver_rating


def test_submit_driver_rating_normal():
    ratings = {}
    ok, msg = submit_driver_rating(ratings, "R1", "U1", "D1", 5, "Great ride")
    assert ok is True
    assert msg == "Driver rated"
    assert ratings["DR-R1"] == {
        "type": "driver",
        "ride_id": "R1",
        "from_id": "U1",
        "to_id": "D1",
        "score": 5,
        "comment": "Great ride",
    }


def test_submit_driver_rating_boundaries_and_default_comment():
    ratings = {}
    ok1, _ = submit_driver_rating(ratings, "R1", "U1", "D1", 1)
    ok2, _ = submit_driver_rating(ratings, "R2", "U1", "D1", 5)
    assert ok1 is True
    assert ok2 is True
    assert ratings["DR-R1"]["comment"] == ""


def test_submit_driver_rating_duplicate():
    ratings = {}
    submit_driver_rating(ratings, "R1", "U1", "D1", 4)
    ok, msg = submit_driver_rating(ratings, "R1", "U1", "D1", 5)
    assert ok is False
    assert msg == "Rating already submitted for this ride"


@pytest.mark.parametrize("bad_score", [0, -1, 0.5, 5.5, 6])
def test_submit_driver_rating_invalid_score(bad_score):
    ratings = {}
    ok, msg = submit_driver_rating(ratings, "R1", "U1", "D1", bad_score)
    assert ok is False
    assert msg == "Score must be between 1 and 5"
    assert ratings == {}
