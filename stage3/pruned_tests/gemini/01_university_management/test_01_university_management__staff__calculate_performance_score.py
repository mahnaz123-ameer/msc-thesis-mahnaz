import pytest
from staff import calculate_performance_score


def test_normal_case():
    ratings = [8, 9, 7, 10, 6]
    # sum = 40, len = 5, average = 8.0
    assert calculate_performance_score(ratings) == 8.0


def test_normal_case_with_rounding():
    ratings = [7, 8, 9]
    # sum = 24, len = 3, average = 8.0 (or test rounding like [7, 8] -> 7.5)
    assert calculate_performance_score([7, 8]) == 7.5
    
    # Needs rounding to 2 decimal places: [8, 9, 9] -> 26 / 3 = 8.666... -> 8.67
    assert calculate_performance_score([8, 9, 9]) == 8.67


def test_empty_list():
    assert calculate_performance_score([]) == 0.0


def test_all_invalid_ratings():
    # Ratings outside the 1-10 range should be filtered out
    ratings = [0, 11, 15, -5]
    assert calculate_performance_score(ratings) is None


def test_mixed_valid_and_invalid_ratings():
    # Only valid ratings (1-10) should be included in the average
    # Valid: [5, 10, 2], Invalid: [0, 12, -1]
    # sum = 17, len = 3, average = 5.666... -> 5.67
    ratings = [5, 0, 10, 12, 2, -1]
    assert calculate_performance_score(ratings) == 5.67


def test_boundary_values():
    # 1 and 10 are valid boundary values
    ratings = [1, 10]
    assert calculate_performance_score(ratings) == 5.5
