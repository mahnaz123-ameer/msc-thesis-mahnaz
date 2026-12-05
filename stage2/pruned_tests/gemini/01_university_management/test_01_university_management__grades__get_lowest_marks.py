import pytest
from grades import get_lowest_marks

def test_normal_case():
    marks = [78, 45, 90, 62, 88]
    assert get_lowest_marks(marks) == 45

def test_single_element_list():
    marks = [55]
    assert get_lowest_marks(marks) == 55

def test_empty_list():
    marks = []
    assert get_lowest_marks(marks) is None

def test_negative_marks():
    marks = [-5, 10, 45, 0]
    assert get_lowest_marks(marks) == -5

def test_duplicate_lowest_marks():
    marks = [12, 85, 90, 12, 45]
    assert get_lowest_marks(marks) == 12

def test_float_marks():
    marks = [88.5, 92.0, 45.5, 60.0]
    assert get_lowest_marks(marks) == 45.5
