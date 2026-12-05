import pytest
from grades import count_failed_students


def test_mixed_marks():
    assert count_failed_students([10, 40, 39, 85, 0]) == 3


def test_all_passed():
    assert count_failed_students([40, 50, 100]) == 0


def test_all_failed():
    assert count_failed_students([0, 20, 39]) == 3


def test_empty_list():
    assert count_failed_students([]) == 0


def test_boundary_40_not_failed():
    assert count_failed_students([40]) == 0


def test_just_below_boundary_failed():
    assert count_failed_students([39.99]) == 1


def test_negative_marks_counted_failed():
    assert count_failed_students([-5]) == 1


def test_tuple_input():
    assert count_failed_students((30, 50)) == 1


def test_generator_input():
    assert count_failed_students(m for m in [10, 20, 60]) == 2


def test_duplicates_counted():
    assert count_failed_students([30, 30, 30]) == 3


def test_returns_int():
    assert isinstance(count_failed_students([10, 50]), int)


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        count_failed_students(None)


def test_string_mark_raises_type_error():
    with pytest.raises(TypeError):
        count_failed_students([30, "20"])


def test_none_mark_raises_type_error():
    with pytest.raises(TypeError):
        count_failed_students([None])
