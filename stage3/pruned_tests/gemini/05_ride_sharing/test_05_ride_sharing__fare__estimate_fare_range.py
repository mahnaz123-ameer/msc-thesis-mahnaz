import pytest
from fare import estimate_fare_range


def test_estimate_fare_range_normal():
    res = estimate_fare_range("bike", 5)
    # min: (25 + 60 + 0) * 1.0 = 85.0
    # max: (25 + 60 + 15*1.5) * 2.5 = 107.5 * 2.5 = 268.75
    assert res == {"min": 85.0, "max": 268.75}
    assert res["min"] < res["max"]


def test_estimate_fare_range_unknown_type():
    res = estimate_fare_range("unknown", 2)
    # min: 40 + 30 = 70; max: (40 + 30 + 6*2) * 2.5 = 82 * 2.5 = 205.0
    assert res == {"min": 70, "max": 205.0}


def test_estimate_fare_range_small_distance():
    res = estimate_fare_range("car", 0.5)
    assert res is not None
    assert res["min"] <= res["max"]


@pytest.mark.parametrize("bad_dist", [0, -1, -10.5])
def test_estimate_fare_range_invalid_distance(bad_dist):
    assert estimate_fare_range("bike", bad_dist) is None


def test_estimate_fare_range_invalid_type_raises():
    with pytest.raises(TypeError):
        estimate_fare_range("bike", None)
