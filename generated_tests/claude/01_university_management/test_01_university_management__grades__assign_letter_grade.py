import pytest

from grades import assign_letter_grade


# ---------- Normal cases (one value inside each band) ----------

def test_marks_in_top_band_return_a_plus():
    assert assign_letter_grade(90) == "A+"


def test_marks_in_75_band_return_a():
    assert assign_letter_grade(77) == "A"


def test_marks_in_70_band_return_a_minus():
    assert assign_letter_grade(72) == "A-"


def test_marks_in_65_band_return_b_plus():
    assert assign_letter_grade(67) == "B+"


def test_marks_in_60_band_return_b():
    assert assign_letter_grade(62) == "B"


def test_marks_in_55_band_return_b_minus():
    assert assign_letter_grade(57) == "B-"


def test_marks_in_50_band_return_c_plus():
    assert assign_letter_grade(52) == "C+"


def test_marks_in_45_band_return_c():
    assert assign_letter_grade(47) == "C"


def test_marks_in_40_band_return_d():
    assert assign_letter_grade(42) == "D"


def test_failing_marks_return_f():
    assert assign_letter_grade(30) == "F"


def test_float_marks_are_accepted():
    assert assign_letter_grade(85.5) == "A+"
    assert assign_letter_grade(64.5) == "B"


def test_return_value_is_string():
    assert isinstance(assign_letter_grade(80), str)
    assert isinstance(assign_letter_grade(10), str)


# ---------- Edge cases: exact thresholds ----------

def test_exact_threshold_80_returns_a_plus():
    assert assign_letter_grade(80) == "A+"


def test_exact_threshold_75_returns_a():
    assert assign_letter_grade(75) == "A"


def test_exact_threshold_70_returns_a_minus():
    assert assign_letter_grade(70) == "A-"


def test_exact_threshold_65_returns_b_plus():
    assert assign_letter_grade(65) == "B+"


def test_exact_threshold_60_returns_b():
    assert assign_letter_grade(60) == "B"


def test_exact_threshold_55_returns_b_minus():
    assert assign_letter_grade(55) == "B-"


def test_exact_threshold_50_returns_c_plus():
    assert assign_letter_grade(50) == "C+"


def test_exact_threshold_45_returns_c():
    assert assign_letter_grade(45) == "C"


def test_exact_threshold_40_returns_d():
    assert assign_letter_grade(40) == "D"


# ---------- Edge cases: just below thresholds ----------

def test_just_below_80_returns_a():
    assert assign_letter_grade(79.99) == "A"


def test_just_below_75_returns_a_minus():
    assert assign_letter_grade(74.99) == "A-"


def test_just_below_70_returns_b_plus():
    assert assign_letter_grade(69.99) == "B+"


def test_just_below_65_returns_b():
    assert assign_letter_grade(64.99) == "B"


def test_just_below_60_returns_b_minus():
    assert assign_letter_grade(59.99) == "B-"


def test_just_below_55_returns_c_plus():
    assert assign_letter_grade(54.99) == "C+"


def test_just_below_50_returns_c():
    assert assign_letter_grade(49.99) == "C"


def test_just_below_45_returns_d():
    assert assign_letter_grade(44.99) == "D"


def test_just_below_40_returns_f():
    assert assign_letter_grade(39.99) == "F"


# ---------- Edge cases: valid range limits ----------

def test_maximum_marks_100_returns_a_plus():
    assert assign_letter_grade(100) == "A+"


def test_minimum_marks_0_returns_f():
    assert assign_letter_grade(0) == "F"
    assert assign_letter_grade(0.0) == "F"


# ---------- Out-of-range and None inputs ----------

def test_none_returns_none():
    assert assign_letter_grade(None) is None


def test_negative_marks_return_none():
    assert assign_letter_grade(-1) is None
    assert assign_letter_grade(-0.01) is None


def test_marks_above_100_return_none():
    assert assign_letter_grade(100.01) is None
    assert assign_letter_grade(150) is None


def test_infinite_marks_return_none():
    assert assign_letter_grade(float("inf")) is None
    assert assign_letter_grade(float("-inf")) is None


# ---------- Invalid input types ----------

def test_string_input_raises_type_error():
    with pytest.raises(TypeError):
        assign_letter_grade("85")


def test_list_input_raises_type_error():
    with pytest.raises(TypeError):
        assign_letter_grade([85])


def test_dict_input_raises_type_error():
    with pytest.raises(TypeError):
        assign_letter_grade({"marks": 85})


# ---------- Parametrized coverage of all bands ----------

@pytest.mark.parametrize(
    "marks, expected",
    [
        (100, "A+"),
        (80, "A+"),
        (79, "A"),
        (75, "A"),
        (74, "A-"),
        (70, "A-"),
        (69, "B+"),
        (65, "B+"),
        (64, "B"),
        (60, "B"),
        (59, "B-"),
        (55, "B-"),
        (54, "C+"),
        (50, "C+"),
        (49, "C"),
        (45, "C"),
        (44, "D"),
        (40, "D"),
        (39, "F"),
        (0, "F"),
        (-5, None),
        (101, None),
    ],
)
def test_letter_grade_table(marks, expected):
    assert assign_letter_grade(marks) == expected
