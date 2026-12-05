import pytest
from safety import calculate_distance


def test_calculate_distance_normal():
    assert calculate_distance((0, 0), (3, 4)) == 5.0
    assert calculate_distance((23.8103, 90.4125), (23.8203, 90.4225)) == 0.0141


def test_calculate_distance_same_point_and_negative():
    assert calculate_distance((1.5, -2.5), (1.5, -2.5)) == 0.0
    assert calculate_distance((-3, -4), (0, 0)) == 5.0


@pytest.mark.parametrize("p1,p2", [(None, (1, 2)), ((1, 2), None), ((), (1, 2)), ((1, 2), ())])
def test_calculate_distance_empty_or_none(p1, p2):
    assert calculate_distance(p1, p2) is None


def test_calculate_distance_malformed_point_raises():
    with pytest.raises(ValueError):
        calculate_distance((1,), (1, 2))
