import pytest
from rating import get_average_rating


def _sample_ratings():
    return {
        "DR-1": {"type": "driver", "to_id": "D1", "score": 5},
        "DR-2": {"type": "driver", "to_id": "D1", "score": 4},
        "DR-3": {"type": "driver", "to_id": "D1", "score": 5},
        "RR-1": {"type": "rider", "to_id": "D1", "score": 1},
        "DR-4": {"type": "driver", "to_id": "D2", "score": 2},
    }


def test_get_average_rating_normal():
    ratings = _sample_ratings()
    assert get_average_rating(ratings, "D1", "driver") == 4.67
    assert get_average_rating(ratings, "D1", "rider") == 1.0


def test_get_average_rating_no_ratings_defaults_to_five():
    assert get_average_rating({}, "D1") == 5.0
    assert get_average_rating(_sample_ratings(), "D999") == 5.0


def test_get_average_rating_invalid_ratings_raises():
    with pytest.raises(AttributeError):
        get_average_rating(None, "D1")
