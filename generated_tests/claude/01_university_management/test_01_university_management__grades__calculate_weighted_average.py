import pytest
from grades import calculate_weighted_average


def test_docstring_example():
    assert calculate_weighted_average([(80, 30), (70, 70)]) == 73.0


def test_single_assessment_full_weight():
    assert calculate_weighted_average([(88, 100)]) == 88.0


def test_three_assessments():
    assert calculate_weighted_average([(90, 20), (80, 30), (70, 50)]) == 77.0


def test_empty_returns_zero():
    assert calculate_weighted_average([]) == 0.0


def test_none_returns_zero():
    assert calculate_weighted_average(None) == 0.0


def test_weights_under_100_returns_none():
    assert calculate_weighted_average([(80, 30), (70, 60)]) is None


def test_weights_over_100_returns_none():
    assert calculate_weighted_average([(80, 50), (70, 60)]) is None


def test_zero_weight_component_allowed():
    assert calculate_weighted_average([(50, 0), (80, 100)]) == 80.0


def test_all_zero_marks():
    assert calculate_weighted_average([(0, 40), (0, 60)]) == 0.0


def test_rounding_two_decimals():
    assert calculate_weighted_average([(33.333, 50), (66.667, 50)]) == 50.0


def test_rounding_result():
    assert calculate_weighted_average([(77, 33), (81, 33), (90, 34)]) == pytest.approx(82.74)


def test_float_weights_summing_to_100():
    assert calculate_weighted_average([(80, 50.0), (60, 50.0)]) == 70.0


def test_negative_weight_but_sum_100():
    assert calculate_weighted_average([(100, 110), (50, -10)]) == 105.0


def test_float_weights_imprecise_sum_returns_none():
    # 0.1 * 1000 style floating error: 33.3 + 33.3 + 33.4 may not equal 100 exactly
    weights = [33.3, 33.3, 33.4]
    if sum(weights) != 100:
        assert calculate_weighted_average([(50, w) for w in weights]) is None
    else:
        assert calculate_weighted_average([(50, w) for w in weights]) == 50.0


def test_malformed_tuple_raises_value_error():
    with pytest.raises(ValueError):
        calculate_weighted_average([(80,)])


def test_string_weight_raises_type_error():
    with pytest.raises(TypeError):
        calculate_weighted_average([(80, "100")])
