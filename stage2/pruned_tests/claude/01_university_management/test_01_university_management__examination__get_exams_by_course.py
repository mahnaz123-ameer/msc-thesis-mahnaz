import pytest
from examination import get_exams_by_course


@pytest.fixture
def exams():
    return {
        "E1": {"course_id": "CS101", "date": "2024-05-01", "room": "R1", "results": {}},
        "E2": {"course_id": "MA201", "date": "2024-05-02", "room": "R2", "results": {}},
        "E3": {"course_id": "CS101", "date": "2024-06-01", "room": "R3", "results": {"S1": 70}},
    }


def test_multiple_exams_for_course(exams):
    result = get_exams_by_course(exams, "CS101")
    assert set(result) == {"E1", "E3"}


def test_single_exam_for_course(exams):
    result = get_exams_by_course(exams, "MA201")
    assert result == {"E2": exams["E2"]}


def test_no_exams_for_course(exams):
    assert get_exams_by_course(exams, "PH999") == {}


def test_empty_exams():
    assert get_exams_by_course({}, "CS101") == {}


def test_returned_values_are_same_objects(exams):
    result = get_exams_by_course(exams, "CS101")
    assert result["E1"] is exams["E1"]


def test_returns_new_dict(exams):
    result = get_exams_by_course(exams, "CS101")
    assert result is not exams
    assert len(exams) == 3


def test_course_id_case_sensitive(exams):
    assert get_exams_by_course(exams, "cs101") == {}


def test_course_id_type_sensitive():
    exams = {"E1": {"course_id": 101}}
    assert get_exams_by_course(exams, "101") == {}
    assert get_exams_by_course(exams, 101) == {"E1": {"course_id": 101}}


def test_none_course_id(exams):
    assert get_exams_by_course(exams, None) == {}


def test_none_course_id_matches_none():
    exams = {"E1": {"course_id": None}}
    assert get_exams_by_course(exams, None) == {"E1": {"course_id": None}}


def test_missing_course_id_key_raises_keyerror():
    with pytest.raises(KeyError):
        get_exams_by_course({"E1": {"date": "x"}}, "CS101")


def test_none_exams_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_exams_by_course(None, "CS101")


def test_list_exams_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_exams_by_course([{"course_id": "CS101"}], "CS101")
