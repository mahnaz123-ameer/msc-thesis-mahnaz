import pytest
from rating import get_highly_rated_drivers


def test_get_highly_rated_drivers_normal_and_sorted():
    drivers = {"D1": {}, "D2": {}, "D3": {}, "D4": {}}
    ratings = {}
    # D1: 20 rides, avg 4.8
    for i in range(16):
        ratings[f"DR-1-{i}"] = {"type": "driver", "to_id": "D1", "score": 5}
    for i in range(4):
        ratings[f"DR-1b-{i}"] = {"type": "driver", "to_id": "D1", "score": 4}
    # D2: 20 rides, avg 5.0
    for i in range(20):
        ratings[f"DR-2-{i}"] = {"type": "driver", "to_id": "D2", "score": 5}
    # D3: 19 rides, avg 5.0 (below min_rides=20)
    for i in range(19):
        ratings[f"DR-3-{i}"] = {"type": "driver", "to_id": "D3", "score": 5}
    # D4: 20 rides, avg 4.0 (below min_rating=4.5)
    for i in range(20):
        ratings[f"DR-4-{i}"] = {"type": "driver", "to_id": "D4", "score": 4}

    res = get_highly_rated_drivers(ratings, drivers)
    assert res == [("D2", 5.0, 20), ("D1", 4.8, 20)]


def test_get_highly_rated_drivers_custom_thresholds_and_empty():
    assert get_highly_rated_drivers({}, {}) == []
    drivers = {"D1": {}}
    ratings = {"DR-1": {"type": "driver", "to_id": "D1", "score": 4}}
    assert get_highly_rated_drivers(ratings, drivers, min_rating=4.0, min_rides=1) == [("D1", 4.0, 1)]


def test_get_highly_rated_drivers_invalid_raises():
    with pytest.raises(TypeError):
        get_highly_rated_drivers({}, None)
