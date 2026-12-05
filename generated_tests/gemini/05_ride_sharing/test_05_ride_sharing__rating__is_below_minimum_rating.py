from unittest.mock import patch
import pytest

from rating import is_below_minimum_rating


@patch("rating.get_average_rating")
def test_is_below_minimum_rating_below_threshold(mock_get_avg):
    # Normal case: average rating is below the default threshold (3.5)
    mock_get_avg.return_value = 2.5
    ratings_data = []  # dummy data, since get_average_rating is mocked

    result = is_below_minimum_rating(ratings_data, user_id=1, user_type="driver")

    assert result is True
    mock_get_avg.assert_called_once_with(ratings_data, 1, "driver")


@patch("rating.get_average_rating")
def test_is_below_minimum_rating_above_threshold(mock_get_avg):
    # Normal case: average rating is above the default threshold (3.5)
    mock_get_avg.return_value = 4.2
    ratings_data = []

    result = is_below_minimum_rating(ratings_data, user_id=2)

    assert result is False
    mock_get_avg.assert_called_once_with(ratings_data, 2, "driver")


@patch("rating.get_average_rating")
def test_is_below_minimum_rating_equal_to_threshold(mock_get_avg):
    # Edge case: average rating is exactly equal to the threshold
    mock_get_avg.return_value = 3.5
    ratings_data = []

    result = is_below_minimum_rating(ratings_data, user_id=3, threshold=3.5)

    assert result is False


@patch("rating.get_average_rating")
def test_is_below_minimum_rating_custom_threshold(mock_get_avg):
    # Edge case: custom threshold provided
    mock_get_avg.return_value = 4.0
    ratings_data = []

    # 4.0 is below 4.5, so it should return True
    result = is_below_minimum_rating(
        ratings_data, user_id=4, user_type="rider", threshold=4.5
    )

    assert result is True
    mock_get_avg.assert_called_once_with(ratings_data, 4, "rider")


@patch("rating.get_average_rating")
def test_is_below_minimum_rating_none_average(mock_get_avg):
    # Invalid/Edge input: get_average_rating returns None (e.g., no ratings found)
    # Depending on Python behavior, comparing None < threshold might raise TypeError,
    # but we test how the function behaves if get_average_rating returns None.
    mock_get_avg.return_value = None
    ratings_data = []

    with pytest.raises(TypeError):
        is_below_minimum_rating(ratings_data, user_id=5)
