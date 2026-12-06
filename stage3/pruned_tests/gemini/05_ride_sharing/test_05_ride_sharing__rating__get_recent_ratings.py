import pytest
from rating import get_recent_ratings


def test_get_recent_ratings_normal_and_limit():
    ratings = {
        f"DR-{i}": {"type": "driver", "to_id": "D1", "score": 5}
        for i in range(15)
    }
    ratings["RR-1"] = {"type": "rider", "to_id": "D1", "score": 3}

    recent = get_recent_ratings(ratings, "D1")
    assert len(recent) == 10
    assert [rid for rid, _ in recent] == [f"DR-{i}" for i in range(5, 15)]

    recent_3 = get_recent_ratings(ratings, "D1", last_n=3)
    assert [rid for rid, _ in recent_3] == ["DR-12", "DR-13", "DR-14"]


def test_get_recent_ratings_fewer_than_last_n_and_empty():
    assert get_recent_ratings({}, "D1") == []
    ratings = {"DR-1": {"type": "driver", "to_id": "D1", "score": 4}}
    assert len(get_recent_ratings(ratings, "D1", last_n=10)) == 1


def test_get_recent_ratings_invalid_raises():
    with pytest.raises(AttributeError):
        get_recent_ratings(None, "D1")
