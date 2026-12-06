import pytest
from rating import get_rating_breakdown


def test_get_rating_breakdown_normal():
    ratings = {
        "DR-1": {"type": "driver", "to_id": "D1", "score": 5},
        "DR-2": {"type": "driver", "to_id": "D1", "score": 5},
        "DR-3": {"type": "driver", "to_id": "D1", "score": 3},
        "DR-4": {"type": "driver", "to_id": "D1", "score": 1},
        "RR-1": {"type": "rider", "to_id": "D1", "score": 2},
        "DR-5": {"type": "driver", "to_id": "D2", "score": 4},
    }
    assert get_rating_breakdown(ratings, "D1", "driver") == {1: 1, 2: 0, 3: 1, 4: 0, 5: 2}
    assert get_rating_breakdown(ratings, "D1", "rider") == {1: 0, 2: 1, 3: 0, 4: 0, 5: 0}


def test_get_rating_breakdown_empty():
    assert get_rating_breakdown({}, "D1") == {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}


def test_get_rating_breakdown_invalid_score_raises():
    ratings = {"DR-1": {"type": "driver", "to_id": "D1", "score": 99}}
    with pytest.raises(KeyError):
        get_rating_breakdown(ratings, "D1")
