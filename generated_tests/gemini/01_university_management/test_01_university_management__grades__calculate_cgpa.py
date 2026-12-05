from unittest.mock import patch
import pytest
from grades import calculate_cgpa


@patch("grades.calculate_sgpa")
def test_calculate_cgpa_normal(mock_calculate_sgpa):
    mock_calculate_sgpa.return_value = 3.5
    all_semesters = [
        [(85, 3), (90, 4)],
        [(78, 3), (82, 3)]
    ]
    
    result = calculate_cgpa(all_semesters)
    
    assert result == 3.5
    mock_calculate_sgpa.assert_called_once_with([
        (85, 3), (90, 4), (78, 3), (82, 3)
    ])


@patch("grades.calculate_sgpa")
def test_calculate_cgpa_empty_list(mock_calculate_sgpa):
    result = calculate_cgpa([])
    
    assert result == 0.0
    mock_calculate_sgpa.assert_not_called()


@patch("grades.calculate_sgpa")
def test_calculate_cgpa_empty_semesters(mock_calculate_sgpa):
    mock_calculate_sgpa.return_value = 0.0
    all_semesters = [[], []]
    
    result = calculate_cgpa(all_semesters)
    
    assert result == 0.0
    mock_calculate_sgpa.assert_called_once_with([])


@patch("grades.calculate_sgpa")
def test_calculate_cgpa_single_semester(mock_calculate_sgpa):
    mock_calculate_sgpa.return_value = 3.8
    all_semesters = [
        [(95, 3), (88, 4)]
    ]
    
    result = calculate_cgpa(all_semesters)
    
    assert result == 3.8
    mock_calculate_sgpa.assert_called_once_with([(95, 3), (88, 4)])
