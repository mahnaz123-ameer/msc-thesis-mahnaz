import pytest

from grades import is_eligible_for_scholarship


def test_eligible_with_values_above_thresholds():
    assert is_eligible_for_scholarship(3.9, 95) is True


def test_eligible_at_exact_thresholds():
    assert is_eligible_for_scholarship(3.75, 90) is True


def test_eligible_with_high_values():
    assert is_eligible_for_scholarship(4.0, 100) is True


def test_eligible_just_above_thresholds():
    assert is_eligible_for_scholarship(3.7501, 90.01) is True


def test_ineligible_when_cgpa_below_threshold():
    assert is_eligible_for_scholarship(3.7499, 95) is False


def test_ineligible_when_attendance_below_threshold():
    assert is_eligible_for_scholarship(3.9, 89.999) is False


def test_ineligible_when_cgpa_and_attendance_below_thresholds():
    assert is_eligible_for_scholarship(3.0, 80) is False


def test_ineligible_for_zero_values():
    assert is_eligible_for_scholarship(0, 0) is False


def test_ineligible_for_negative_values():
    assert is_eligible_for_scholarship(-1, -1) is False


def test_ineligible_when_cgpa_is_nan():
    assert is_eligible_for_scholarship(float("nan"), 100) is False


def test_ineligible_when_attendance_is_nan():
    assert is_eligible_for_scholarship(4.0, float("nan")) is False


def test_none_cgpa_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship(None, 95)


def test_none_attendance_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship(4.0, None)


def test_string_cgpa_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship("3.8", 95)


def test_string_attendance_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship(3.8, "95")


def test_list_cgpa_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship([3.8], 95)


def test_list_attendance_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship(3.8, [95])


def test_missing_arguments_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship()


def test_missing_attendance_argument_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_scholarship(3.9)
