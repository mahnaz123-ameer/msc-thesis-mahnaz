import pytest
from rating import submit_rider_rating


def test_submit_rider_rating_normal():
    ratings = {}
    ok, msg = submit_rider_rating(ratings, "R1", "D1", "U1", 4, "Polite")
    assert ok is True
    assert msg == "Rider rated"
    assert ratings["RR-R1"] == {
        "type": "rider",
        "ride_id": "R1",
        "from_id": "D1",
        "to_id": "U1",
        "score": 4,
        "comment": "Polite",
    }


def test_submit_rider_rating_boundaries_and_default_comment():
    ratings = {}
    ok1, _ = submit_rider_rating(ratings, "R1", "D1", "U1", 1)
    ok2, _ = submit_rider_rating(ratings, "R2", "D1", "U1", 5)
    assert ok1 is True
    assert ok2 is True
    assert ratings["RR-R1"]["comment"] == ""


def test_submit_rider_rating_duplicate():
    ratings = {}
    submit_rider_rating(ratings, "R1", "D1", "U1", 5)
    ok, msg = submit_rider_rating(ratings, "R1", "D1", "U1", 3)
    assert ok is False
    assert msg == "Rating already submitted for this ride"


@pytest.mark.parametrize("bad_score", [0, -2, 5.1, 6])
def test_submit_rider_rating_invalid_score(bad_score):
    ratings = {}
    ok, msg = submit_rider_rating(ratings, "R1", "D1", "U1", bad_score)
    assert ok is False
    assert msg == "Score must be between 1 and 5"
    assert ratings == {}
