import pytest
from fees import calculate_library_fine

def test_zero_days_overdue():
    assert calculate_library_fine(0) == 0

def test_normal_days_overdue():
    assert calculate_library_fine(3) == 30

def test_custom_fine_per_day():
    assert calculate_library_fine(4, fine_per_day=15) == 60

def test_fine_reaches_maximum_cap():
    # 50 days * 10 = 500, which hits the default max_fine
    assert calculate_library_fine(50) == 500

def test_fine_exceeds_maximum_cap():
    # 60 days * 10 = 600, should be capped at 500
    assert calculate_library_fine(60) == 500

def test_custom_maximum_cap():
    assert calculate_library_fine(10, fine_per_day=10, max_fine=70) == 70

def test_negative_days_overdue():
    assert calculate_library_fine(-1) is None
    assert calculate_library_fine(-10) is None
