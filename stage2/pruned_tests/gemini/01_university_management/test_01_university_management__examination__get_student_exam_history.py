import pytest
from examination import get_student_exam_history


@pytest.fixture
def sample_exams():
    return {
        "exam_1": {
            "course_id": "CS101",
            "date": "2023-05-10",
            "results": {
                "s1": 85,
                "s2": 90,
            }
        },
        "exam_2": {
            "course_id": "MATH101",
            "date": "2023-05-15",
            "results": {
                "s1": 78,
                "s3": 88,
            }
        },
        "exam_3": {
            "course_id": "PHY101",
            "date": "2023-05-20",
            "results": {
                "s2": 92,
                "s3": 75,
            }
        }
    }


def test_get_student_exam_history_normal(sample_exams):
    """Test retrieving history for a student who has taken multiple exams."""
    history = get_student_exam_history(sample_exams, "s1")
    
    expected = {
        "exam_1": {
            "course_id": "CS101",
            "date": "2023-05-10",
            "marks": 85,
        },
        "exam_2": {
            "course_id": "MATH101",
            "date": "2023-05-15",
            "marks": 78,
        }
    }
    
    assert history == expected


def test_get_student_exam_history_single_exam(sample_exams):
    """Test retrieving history for a student who has taken only one exam."""
    history = get_student_exam_history(sample_exams, "s2")
    
    expected = {
        "exam_1": {
            "course_id": "CS101",
            "date": "2023-05-10",
            "marks": 90,
        },
        "exam_3": {
            "course_id": "PHY101",
            "date": "2023-05-20",
            "marks": 92,
        }
    }
    
    assert history == expected


def test_get_student_exam_history_no_exams_taken(sample_exams):
    """Test retrieving history for a student ID that does not exist in any exam results."""
    history = get_student_exam_history(sample_exams, "non_existent_student")
    assert history == {}


def test_get_student_exam_history_empty_exams():
    """Test with an empty exams dictionary."""
    history = get_student_exam_history({}, "s1")
    assert history == {}


def test_get_student_exam_history_exam_with_empty_results():
    """Test handling of an exam that has an empty results dictionary."""
    exams = {
        "exam_1": {
            "course_id": "CS101",
            "date": "2023-05-10",
            "results": {}
        }
    }
    history = get_student_exam_history(exams, "s1")
    assert history == {}
