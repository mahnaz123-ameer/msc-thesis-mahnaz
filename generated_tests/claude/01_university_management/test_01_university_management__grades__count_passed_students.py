import pytest
from grades import count_passed_students


def test_mixed_marks():
    assert count_passed_students([10, 40, 39, 85, 100]) == 3


def test_all_passed():
    assert count_passed_students([40, 50, 100]) == 3


def test_all_failed():
    assert count_passed_students([0, 20, 39]) == 0


def test_empty_list():
    assert count_passed_students([]) == 0


def test_boundary_40_passes():
    assert count_passed_students([40]) == 1


def test_just_below_boundary():
    assert count_passed_students([39.99]) == 0


def test_float_pass():
    assert count_passed_students([40.0, 40.01]) == 2


def test_above_100_counted():
    assert count_passed_students([150]) == 1


def test_tuple_input():
    assert count_passed_students((30, 50)) == 1


def test_generator_input():
    assert count_passed_students(m for m in [10, 60, 70]) == 2


def test_returns_int():
    assert isinstance(count_passed_students([10, 50]), int)


def test_passed_plus_failed_equals_total():
    marks = [0, 39, 40, 41, 100, 25]
    passed = count_passed_students(marks)
    assert passed + sum(1 for m in marks if m < 40) == len(marks)


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        count_passed_students(None)


def test_string_mark_raises_type_error():
    with pytest.raises(TypeError):
        count_passed_students(["50"])
