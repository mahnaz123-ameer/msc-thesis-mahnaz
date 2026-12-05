import pytest
from rating import submit_driver_rating


def test_submit_success():
    ratings = {}
    assert submit_driver_rating(ratings, "R1", "U1", "D1", 5, "Great") == (True, "Driver rated")
    assert ratings["DR-R1"] == {
        "type": "driver", "ride_id": "R1", "from_id": "U1",
        "to_id": "D1", "score": 5, "comment": "Great",
    }


def test_default_comment_empty():
    ratings = {}
    submit_driver_rating(ratings, "R1", "U1", "D1", 4)
    assert ratings["DR-R1"]["comment"] == ""


@pytest.mark.parametrize("score", [1, 2, 3, 4, 5, 1.0, 4.5, 5.0])
def test_valid_scores(score):
    ratings = {}
    ok, _ = submit_driver_rating(ratings, "R1", "U1", "D1", score)
    assert ok is True


@pytest.mark.parametrize("score", [0, -1, 6, 0.99, 5.01, 100])
def test_invalid_scores(score):
    ratings = {}
    assert submit_driver_rating(ratings, "R1", "U1", "D1", score) == (False, "Score must be between 1 and 5")
    assert ratings == {}


def test_duplicate_rating():
    ratings = {}
    submit_driver_rating(ratings, "R1", "U1", "D1", 5)
    assert submit_driver_rating(ratings, "R1", "U1", "D1", 3) == (False, "Rating already submitted for this ride")
    assert ratings["DR-R1"]["score"] == 5


def test_score_checked_before_duplicate():
    ratings = {"DR-R1": {}}
    assert submit_driver_rating(ratings, "R1", "U1", "D1", 9) == (False, "Score must be between 1 and 5")


def test_rider_rating_same_ride_does_not_block():
    ratings = {"RR-R1": {"type": "rider"}}
    ok, _ = submit_driver_rating(ratings, "R1", "U1", "D1", 5)
    assert ok is True
    assert "DR-R1" in ratings


def test_integer_ride_id():
    ratings = {}
    submit_driver_rating(ratings, 42, "U1", "D1", 5)
    assert "DR-42" in ratings


def test_none_score_raises():
    with pytest.raises(TypeError):
        submit_driver_rating({}, "R1", "U1", "D1", None)


def test_string_score_raises():
    with pytest.raises(TypeError):
        submit_driver_rating({}, "R1", "U1", "D1", "5")
