import pytest
from grades import get_grade_distribution

GRADES = ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "D", "F"]


def test_empty_list_all_zero():
    assert get_grade_distribution([]) == {g: 0 for g in GRADES}


def test_keys_always_present():
    assert set(get_grade_distribution([75])) == set(GRADES)


def test_total_count_matches_valid_marks():
    marks = [95, 85, 75, 65, 55, 45, 35, 25]
    dist = get_grade_distribution(marks)
    assert sum(dist.values()) == len(marks)


def test_perfect_score_is_a_plus():
    dist = get_grade_distribution([100])
    assert dist["A+"] == 1
    assert sum(dist.values()) == 1


def test_zero_is_f():
    dist = get_grade_distribution([0])
    assert dist["F"] == 1
    assert sum(dist.values()) == 1


def test_failing_marks_are_f():
    dist = get_grade_distribution([10, 20, 30])
    assert dist["F"] == 3


def test_duplicate_marks_counted():
    dist = get_grade_distribution([100, 100, 100])
    assert dist["A+"] == 3


def test_same_mark_same_grade():
    dist = get_grade_distribution([72, 72])
    assert max(dist.values()) == 2


def test_invalid_marks_ignored():
    dist = get_grade_distribution([150, -10])
    assert sum(dist.values()) == 0


def test_mixed_valid_and_invalid():
    dist = get_grade_distribution([100, 200, 0])
    assert sum(dist.values()) == 2
    assert dist["A+"] == 1
    assert dist["F"] == 1


def test_returns_new_dict_each_call():
    a = get_grade_distribution([100])
    b = get_grade_distribution([100])
    assert a == b
    assert a is not b


def test_values_are_ints():
    dist = get_grade_distribution([50, 90])
    assert all(isinstance(v, int) for v in dist.values())


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        get_grade_distribution(None)
