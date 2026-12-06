import pytest
from rating import get_rating_count


def test_get_rating_count_normal():
    ratings = {
        "DR-1": {"type": "driver", "to_id": "D1", "score": 5},
        "DR-2": {"type": "driver", "to_id": "D1", "score": 4},
        "RR-1": {"type": "rider", "to_id": "D1", "score": 5},
        "DR-3": {"type": "driver", "to_id": "D2", "score": 3},
    }
    assert get_rating_count(ratings, "D1") == 2
    assert get_rating_count(ratings, "D1", "rider") == 1
    assert get_rating_count(ratings, "D999") == 0


def test_get_rating_count_empty():
    assert get_rating_count({}, "D1") == 0


def test_get_rating_count_invalid_raises():
    with pytest.raises(AttributeError):
        get_rating_count(None, "D1")
