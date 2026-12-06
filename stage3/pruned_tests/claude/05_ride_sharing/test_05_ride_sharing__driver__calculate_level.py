import pytest
from driver import calculate_level


@pytest.mark.parametrize("rides", [   49])
def test_bronze(rides):
    assert calculate_level(rides) == "Bronze"


@pytest.mark.parametrize("rides", [50,  199])
def test_silver(rides):
    assert calculate_level(rides) == "Silver"


@pytest.mark.parametrize("rides", [200,  499])
def test_gold(rides):
    assert calculate_level(rides) == "Gold"


@pytest.mark.parametrize("rides", [500, 501, ])
def test_platinum(rides):
    assert calculate_level(rides) == "Platinum"


def test_negative_rides_bronze():
    assert calculate_level(-5) == "Bronze"


def test_float_boundaries():
    assert calculate_level(49.9) == "Bronze"
    assert calculate_level(199.99) == "Silver"
    assert calculate_level(499.5) == "Gold"


def test_string_input_raises():
    with pytest.raises(TypeError):
        calculate_level("100")


def test_none_input_raises():
    with pytest.raises(TypeError):
        calculate_level(None)
