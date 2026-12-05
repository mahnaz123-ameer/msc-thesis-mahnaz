import pytest
from unittest.mock import patch
from examination import get_top_performers

# Tests assume get_exam_results is imported or available in the examination module.
# We will mock examination.get_exam_results to isolate the test.

@patch('examination.get_exam_results')
def test_get_top_performers_normal(mock_get_results):
    # Mock return value: dictionary of student names and their scores
    mock_get_results.return_value = {
        "Alice": 85,
        "Bob": 92,
        "Charlie": 78,
        "David": 95,
        "Eve": 88,
        "Frank": 90
    }
    
    # Request top 3 performers
    top_3 = get_top_performers({}, "MATH101", top_n=3)
    
    # Expected: sorted descending by score, limited to top 3
    assert top_3 == [
        ("David", 95),
        ("Bob", 92),
        ("Frank", 90)
    ]

@patch('examination.get_exam_results')
def test_get_top_performers_default_top_n(mock_get_results):
    # Test default top_n = 5 when more than 5 results exist
    mock_get_results.return_value = {
        "S1": 50,
        "S2": 60,
        "S3": 70,
        "S4": 80,
        "S5": 90,
        "S6": 100
    }
    
    top_performers = get_top_performers({}, "PHYS101")
    
    assert len(top_performers) == 5
    assert top_performers == [
        ("S6", 100),
        ("S5", 90),
        ("S4", 80),
        ("S3", 70),
        ("S2", 60)
    ]

@patch('examination.get_exam_results')
def test_get_top_performers_fewer_than_top_n(mock_get_results):
    # Test when total results are fewer than requested top_n
    mock_get_results.return_value = {
        "Alice": 88,
        "Bob": 92
    }
    
    top_performers = get_top_performers({}, "CHEM101", top_n=5)
    
    assert top_performers == [
        ("Bob", 92),
        ("Alice", 88)
    ]

@patch('examination.get_exam_results')
def test_get_top_performers_empty_results(mock_get_results):
    # Test when exam results are empty (None or empty dict)
    mock_get_results.return_value = {}
    
    top_performers = get_top_performers({}, "HIST101", top_n=3)
    assert top_performers == []

@patch('examination.get_exam_results')
def test_get_top_performers_none_results(mock_get_results):
    # Test when exam results return None
    mock_get_results.return_value = None
    
    top_performers = get_top_performers({}, "HIST101", top_n=3)
    assert top_performers == []

@patch('examination.get_exam_results')
def test_get_top_performers_top_n_zero(mock_get_results):
    # Test edge case where top_n is 0
    mock_get_results.return_value = {
        "Alice": 90,
        "Bob": 80
    }
    
    top_performers = get_top_performers({}, "MATH101", top_n=0)
    assert top_performers == []

@patch('examination.get_exam_results')
def test_get_top_performers_tie_scores(mock_get_results):
    # Test handling of tied scores
    mock_get_results.return_value = {
        "Alice": 90,
        "Bob": 90,
        "Charlie": 85
    }
    
    top_performers = get_top_performers({}, "BIO101", top_n=2)
    
    # Both Alice and Bob have 90, order between them depends on Python's sort stability or dictionary order
    assert len(top_performers) == 2
    assert top_performers[0][1] == 90
    assert top_performers[1][1] == 90
    assert {"Alice", "Bob"} == {top_performers[0][0], top_performers[1][0]}
