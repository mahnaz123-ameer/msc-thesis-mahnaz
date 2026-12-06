import pytest
from grades import get_grade_distribution

def test_get_grade_distribution_normal(monkeypatch):
    # Mock assign_letter_grade to avoid dependency issues if not imported directly
    import grades
    monkeypatch.setattr(grades, "assign_letter_grade", lambda m: "A" if m >= 85 else "F")
    
    marks = [90, 85, 40, 50]
    result = get_grade_distribution(marks)
    
    assert result["A"] == 2
    assert result["F"] == 2
    assert result["A+"] == 0

def test_get_grade_distribution_empty_list():
    result = get_grade_distribution([])
    expected = {"A+": 0, "A": 0, "A-": 0, "B+": 0, "B": 0,
                "B-": 0, "C+": 0, "C": 0, "D": 0, "F": 0}
    assert result == expected

def test_get_grade_distribution_ignored_grades(monkeypatch):
    import grades
    # Suppose assign_letter_grade returns None for invalid marks
    monkeypatch.setattr(grades, "assign_letter_grade", lambda m: "B" if 70 <= m <= 80 else None)
    
    marks = [75, 150, -10, 78]
    result = get_grade_distribution(marks)
    
    assert result["B"] == 2
    assert sum(result.values()) == 2

def test_get_grade_distribution_all_grades(monkeypatch):
    import grades
    grades_map = {
        95: "A+", 90: "A", 85: "A-",
        80: "B+", 75: "B", 70: "B-",
        65: "C+", 60: "C", 50: "D", 40: "F"
    }
    monkeypatch.setattr(grades, "assign_letter_grade", lambda m: grades_map.get(m))
    
    marks = list(grades_map.keys())
    result = get_grade_distribution(marks)
    
    for grade in result:
        assert result[grade] == 1
