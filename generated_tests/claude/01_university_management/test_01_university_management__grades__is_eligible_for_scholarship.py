import pytest
from grades import is_eligible_for_scholarship


def test_eligible_high_cgpa_and_attendance():
    assert is_eligible_for_scholarship(3.9, 95) is True


def test_eligible_at_both_boundaries():
    assert is_eligible_for_scholarship(3.75, 90) is True


def test_cgpa_just_below_threshold():
    assert is_eligible_for_scholarship(3.74, 95) is False


def test_attendance_just_below_threshold():
    assert is_eligible_for_scholarship(3.9, 89.99) is False


def test_both_below_threshold():
    assert is_eligible_for_scholarship(3.0, 80) is False


def test_perfect_scores():
    assert is_eligible_for_scholarship(4.0, 100) is True


def test_zero_values():
    assert is_eligible_for_scholarship(0, 0) is False


@pytest.mark.parametrize(
    "cgpa, attendance, expected",
    [
        (3.75, 90, True),
        (3.75, 89, False),
        (3.7, 90, False),
        (4.0, 90.5, True),
    ],
)
def test_boundary_combinations(cgpa, attendance, expected):
    assert is_eligible_for_scholarship(cgpa, attendance) is expected


def test_none_cgpa_raises():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship(None, 95)


def test_string_cgpa_raises():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship("3.9", 95)


def test_none_attendance_with_eligible_cgpa_raises():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship(3.9, None)


def test_invalid_attendance_short_circuits_when_cgpa_low():
    assert is_eligible_for_scholarship(2.0, None) is False
