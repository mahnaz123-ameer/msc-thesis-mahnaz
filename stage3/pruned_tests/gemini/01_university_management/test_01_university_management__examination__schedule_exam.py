import pytest
from examination import schedule_exam


def test_schedule_exam_success():
    exams = {}
    success, message = schedule_exam(
        exams, 
        exam_id="E101", 
        course_id="CS101", 
        date="2023-12-01", 
        duration_mins=120, 
        room="Hall A"
    )
    
    assert success is True
    assert message == "Exam scheduled"
    assert "E101" in exams
    assert exams["E101"] == {
        "course_id": "CS101",
        "date": "2023-12-01",
        "duration_mins": 120,
        "room": "Hall A",
        "results": {},
    }


def test_schedule_exam_duplicate_id():
    exams = {
        "E101": {
            "course_id": "CS101",
            "date": "2023-12-01",
            "duration_mins": 120,
            "room": "Hall A",
            "results": {},
        }
    }
    
    success, message = schedule_exam(
        exams, 
        exam_id="E101", 
        course_id="MATH101", 
        date="2023-12-02", 
        duration_mins=90, 
        room="Hall B"
    )
    
    assert success is False
    assert message == "Exam ID already exists"
    # Ensure the existing exam wasn't overwritten
    assert exams["E101"]["course_id"] == "CS101"


def test_schedule_exam_zero_duration():
    exams = {}
    success, message = schedule_exam(
        exams, 
        exam_id="E102", 
        course_id="PHYS101", 
        date="2023-12-03", 
        duration_mins=0, 
        room="Lab 1"
    )
    
    assert success is False
    assert message == "Duration must be positive"
    assert "E102" not in exams


def test_schedule_exam_negative_duration():
    exams = {}
    success, message = schedule_exam(
        exams, 
        exam_id="E103", 
        course_id="CHEM101", 
        date="2023-12-04", 
        duration_mins=-45, 
        room="Lab 2"
    )
    
    assert success is False
    assert message == "Duration must be positive"
    assert "E103" not in exams
