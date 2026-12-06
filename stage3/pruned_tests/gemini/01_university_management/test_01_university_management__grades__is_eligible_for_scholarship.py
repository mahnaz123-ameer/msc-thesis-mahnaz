import pytest
from grades import is_eligible_for_scholarship


def test_eligible_normal():
    # CGPA well above threshold, attendance well above threshold
    assert is_eligible_for_scholarship(3.9, 95) is True


def test_eligible_exact_boundaries():
    # Exactly on the threshold for both CGPA and attendance
    assert is_eligible_for_scholarship(3.75, 90) is True


def test_ineligible_low_cgpa():
    # CGPA below threshold, attendance above
    assert is_eligible_for_scholarship(3.74, 95) is False


def test_ineligible_low_attendance():
    # CGPA above threshold, attendance below
    assert is_eligible_for_scholarship(3.8, 89) is False








def test_invalid_input_types():
    # Passing invalid types should raise a TypeError when compared
    with pytest.raises(TypeError):
        is_eligible_for_scholarship("3.8", 95)

    with pytest.raises(TypeError):
        is_eligible_for_scholarship(3.8, "90")

    with pytest.raises(TypeError):
        is_eligible_for_scholarship(None, 90)
