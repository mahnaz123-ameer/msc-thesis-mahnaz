import pytest
from examination import has_room_conflict


@pytest.fixture
def exams():
    return {
        "E1": {"course_id": "CS101", "date": "2024-05-01", "duration_mins": 120, "room": "R1", "results": {}},
        "E2": {"course_id": "MA201", "date": "2024-05-02", "duration_mins": 90, "room": "R2", "results": {}},
    }


def test_conflict_same_room_same_date(exams):
    assert has_room_conflict(exams, "R1", "2024-05-01", 60) is True


def test_no_conflict_same_room_different_date(exams):
    assert has_room_conflict(exams, "R1", "2024-05-02", 60) is False


def test_no_conflict_different_room_same_date(exams):
    assert has_room_conflict(exams, "R2", "2024-05-01", 60) is False


def test_no_conflict_unknown_room(exams):
    assert has_room_conflict(exams, "R99", "2024-05-01", 60) is False


def test_empty_exams_no_conflict():
    assert has_room_conflict({}, "R1", "2024-05-01", 60) is False


def test_second_exam_conflict_detected(exams):
    assert has_room_conflict(exams, "R2", "2024-05-02", 30) is True


def test_duration_is_ignored(exams):
    assert has_room_conflict(exams, "R1", "2024-05-01", 0) is True
    assert has_room_conflict(exams, "R1", "2024-05-01", -10) is True
    assert has_room_conflict(exams, "R1", "2024-05-01", None) is True


def test_room_case_sensitive(exams):
    assert has_room_conflict(exams, "r1", "2024-05-01", 60) is False


def test_date_must_match_exactly(exams):
    assert has_room_conflict(exams, "R1", "2024/05/01", 60) is False


def test_does_not_modify_exams(exams):
    before = {k: dict(v) for k, v in exams.items()}
    has_room_conflict(exams, "R1", "2024-05-01", 60)
    assert exams == before


def test_return_type_bool(exams):
    assert isinstance(has_room_conflict(exams, "R1", "2024-05-01", 60), bool)
    assert isinstance(has_room_conflict(exams, "RX", "2024-05-01", 60), bool)


def test_missing_room_key_raises_keyerror():
    with pytest.raises(KeyError):
        has_room_conflict({"E1": {"date": "2024-05-01"}}, "R1", "2024-05-01", 60)


def test_none_exams_raises_attribute_error():
    with pytest.raises(AttributeError):
        has_room_conflict(None, "R1", "2024-05-01", 60)


def test_missing_date_key_only_checked_when_room_matches():
    exams = {"E1": {"room": "R2"}}
    assert has_room_conflict(exams, "R1", "2024-05-01", 60) is False
