from grades import is_eligible_for_retake
import json
import pytest


def test_is_eligible_for_retake_01_normal_example():
    result = is_eligible_for_retake(marks=39, max_retakes=10, retake_count=3)
    assert type(result).__name__ == 'tuple'

def test_is_eligible_for_retake_02_marks():
    result = is_eligible_for_retake(marks=85, max_retakes=10, retake_count=3)
    assert type(result).__name__ == 'tuple'

def test_is_eligible_for_retake_03_zero_marks():
    result = is_eligible_for_retake(marks=0, max_retakes=10, retake_count=3)
    assert type(result).__name__ == 'tuple'

def test_is_eligible_for_retake_04_one_marks():
    result = is_eligible_for_retake(marks=1, max_retakes=10, retake_count=3)
    assert type(result).__name__ == 'tuple'

def test_is_eligible_for_retake_05_marks():
    result = is_eligible_for_retake(marks=10, max_retakes=10, retake_count=3)
    assert type(result).__name__ == 'tuple'

def test_is_eligible_for_retake_06_marks():
    result = is_eligible_for_retake(marks=100, max_retakes=10, retake_count=3)
    assert type(result).__name__ == 'tuple'

def test_is_eligible_for_retake_07_negative_marks():
    result = is_eligible_for_retake(marks=-1, max_retakes=10, retake_count=3)
    assert type(result).__name__ == 'tuple'

def test_is_eligible_for_retake_08_lower_boundary_marks():
    result = is_eligible_for_retake(marks=38, max_retakes=10, retake_count=3)
    assert type(result).__name__ == 'tuple'

def test_is_eligible_for_retake_09_upper_boundary_marks():
    result = is_eligible_for_retake(marks=40, max_retakes=10, retake_count=3)
    assert type(result).__name__ == 'tuple'

def test_is_eligible_for_retake_10_zero_max_retakes():
    result = is_eligible_for_retake(marks=39, max_retakes=0, retake_count=3)
    assert type(result).__name__ == 'tuple'
