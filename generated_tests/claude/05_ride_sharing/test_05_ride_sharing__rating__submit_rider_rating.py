import pytest
from rating import submit_rider_rating


def test_submit_success():
    ratings = {}
    assert submit_rider_rating(ratings, "R1", "D1", "U1", 4, "Polite") == (True, "Rider rated")
    assert ratings["RR-R1"] == {
        "type": "rider", "ride_id": "R1", "from_id": "D1",
        "to_id": "U1", "score": 4, "comment": "Polite",
    }


def test_default_comment_empty():
    ratings = {}
    submit_rider_rating(ratings, "R1", "D1", "U1", 3)
    assert ratings["RR-R1"]["comment"] == ""


@pytest.mark.parametrize("score", [1, 3, 5, 2.5])
def test_valid_scores(score):
    ratings = {}
    assert submit_rider_rating(ratings, "R1", "D1", "U1", score) == (True, "Rider rated")


@pytest.mark.parametrize("score", [0, -3, 6, 0.5, 5.5])
def test_invalid_scores(score):
    ratings = {}
    assert submit_rider_rating(ratings, "R1", "D1", "U1", score) == (False, "Score must be between 1 and 5")
    assert ratings == {}


def test_duplicate_rating():
    ratings = {}
    submit_rider_rating(ratings, "R1", "D1", "U1", 5)
    assert submit_rider_rating(ratings, "R1", "D1", "U1", 1) == (False, "Rating already submitted for this ride")
    assert ratings["RR-R1"]["score"] == 5


def test_score_checked_before_duplicate():
    ratings = {"RR-R1": {}}
    assert submit_rider_rating(ratings, "R1", "D1", "U1", 0) == (False, "Score must be between 1 and 5")


def test_driver_rating_same_ride_does_not_block():
    ratings = {"DR-R1": {"type": "driver"}}
    ok, _ = submit_rider_rating(ratings, "R1", "D1", "U1", 5)
    assert ok is True
    assert len(ratings) == 2


def test_different_rides_independent():
    ratings = {}
    submit_rider_rating(ratings, "R1", "D1", "U1", 5)
    ok, _ = submit_rider_rating(ratings, "R2", "D1", "U1", 4)
    assert ok is True
    assert set(ratings) == {"RR-R1", "RR-R2"}


def test_none_score_raises():
    with pytest.raises(TypeError):
        submit_rider_rating({}, "R1", "D1", "U1", None)


def test_none_ratings_raises():
    with pytest.raises(TypeError):
        submit_rider_rating(None, "R1", "D1", "U1", 5)
