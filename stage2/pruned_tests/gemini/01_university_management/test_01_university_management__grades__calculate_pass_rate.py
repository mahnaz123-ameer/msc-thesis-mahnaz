import pytest
from grades import calculate_pass_rate


def test_normal_pass_rate(monkeypatch):
    """Test standard case with a mix of passing and failing grades."""
    # Assuming standard pass mark is usually 40 or 50, but let's mock 
    # count_passed_students behavior or test based on common logic.
    # Since count_passed_students is called internally, we can mock it 
    # to test calculate_pass_rate independently of count_passed_students implementation.
    import grades
    monkeypatch.setattr(grades, "count_passed_students", lambda lst: 3)
    
    marks = [30, 45, 60, 75, 80]
    # 3 passed out of 5 = 60.0%
    assert calculate_pass_rate(marks) == 60.0


def test_empty_list():
    """Test edge case where marks list is empty."""
    assert calculate_pass_rate([]) == 0.0


def test_all_passed(monkeypatch):
    """Test edge case where all students passed."""
    import grades
    monkeypatch.setattr(grades, "count_passed_students", lambda lst: len(lst))
    
    marks = [50, 60, 70]
    assert calculate_pass_rate(marks) == 100.0


def test_all_failed(monkeypatch):
    """Test edge case where all students failed."""
    import grades
    monkeypatch.setattr(grades, "count_passed_students", lambda lst: 0)
    
    marks = [10, 20, 30]
    assert calculate_pass_rate(marks) == 0.0


def test_rounding(monkeypatch):
    """Test that the pass rate is correctly rounded to 2 decimal places."""
    import grades
    # 1 passed out of 3 = 33.333...% -> should round to 33.33
    monkeypatch.setattr(grades, "count_passed_students", lambda lst: 1)
    
    marks = [30, 50, 60]
    assert calculate_pass_rate(marks) == 33.33
