import pytest

from grades import assign_grade_point


# ---------- Normal cases (one value inside each band) ----------

def test_marks_in_top_band_return_4_0():
    assert assign_grade_point(90) == 4.0


def test_marks_in_75_band_return_3_75():
    assert assign_grade_point(77) == 3.75


def test_marks_in_70_band_return_3_5():
    assert assign_grade_point(72) == 3.5


def test_marks_in_65_band_return_3_25():
    assert assign_grade_point(67) == 3.25


def test_marks_in_60_band_return_3_0():
    assert assign_grade_point(62) == 3.0


def test_marks_in_55_band_return_2_75():
    assert assign_grade_point(57) == 2.75


def test_marks_in_50_band_return_2_5():
    assert assign_grade_point(52) == 2.5


def test_marks_in_45_band_return_2_25():
    assert assign_grade_point(47) == 2.25


def test_marks_in_40_band_return_2_0():
    assert assign_grade_point(42) == 2.0


def test_failing_marks_return_0_0():
    assert assign_grade_point(30) == 0.0


def test_float_marks_are_accepted():
    assert assign_grade_point(85.5) == 4.0
    assert assign_grade_point(64.5) == 3.0


def test_return_value_is_float():
    assert isinstance(assign_grade_point(80), float)
    assert isinstance(assign_grade_point(10), float)


# ---------- Edge cases: exact thresholds ----------

def test_exact_threshold_80_returns_4_0():
    assert assign_grade_point(80) == 4.0


def test_exact_threshold_75_returns_3_75():
    assert assign_grade_point(75) == 3.75


def test_exact_threshold_70_returns_3_5():
    assert assign_grade_point(70) == 3.5


def test_exact_threshold_65_returns_3_25():
    assert assign_grade_point(65) == 3.25


def test_exact_threshold_60_returns_3_0():
    assert assign_grade_point(60) == 3.0


def test_exact_threshold_55_returns_2_75():
    assert assign_grade_point(55) == 2.75


def test_exact_threshold_50_returns_2_5():
    assert assign_grade_point(50) == 2.5


def test_exact_threshold_45_returns_2_25():
    assert assign_grade_point(45) == 2.25


def test_exact_threshold_40_returns_2_0():
    assert assign_grade_point(40) == 2.0


# ---------- Edge cases: just below thresholds ----------

def test_just_below_80_returns_3_75():
    assert assign_grade_point(79.99) == 3.75


def test_just_below_75_returns_3_5():
    assert assign_grade_point(74.99) == 3.5


def test_just_below_70_returns_3_25():
    assert assign_grade_point(69.99) == 3.25


def test_just_below_65_returns_3_0():
    assert assign_grade_point(64.99) == 3.0


def test_just_below_60_returns_2_75():
    assert assign_grade_point(59.99) == 2.75


def test_just_below_55_returns_2_5():
    assert assign_grade_point(54.99) == 2.5


def test_just_below_50_returns_2_25():
    assert assign_grade_point(49.99) == 2.25


def test_just_below_45_returns_2_0():
    assert assign_grade_point(44.99) == 2.0


def test_just_below_40_returns_0_0():
    assert assign_grade_point(39.99) == 0.0


# ---------- Edge cases: valid range limits ----------

def test_maximum_marks_100_returns_4_0():
    assert assign_grade_point(100) == 4.0


def test_minimum_marks_0_returns_0_0():
    assert assign_grade_point(0) == 0.0


# ---------- Out-of-range and None inputs ----------

def test_none_returns_none():
    assert assign_grade_point(None) is None


def test_negative_marks_return_none():
    assert assign_grade_point(-1) is None
    assert assign_grade_point(-0.01) is None


def test_marks_above_100_return_none():
    assert assign_grade_point(100.01) is None
    assert assign_grade_point(150) is None


def test_infinite_marks_return_none():
    assert assign_grade_point(float("inf")) is None
    assert assign_grade_point(float("-inf")) is None


# ---------- Invalid input types ----------

def test_string_input_raises_type_error():
    with pytest.raises(TypeError):
        assign_grade_point("85")


def test_list_input_raises_type_error():
    with pytest.raises(TypeError):
        assign_grade_point([85])


def test_dict_input_raises_type_error():
    with pytest.raises(TypeError):
        assign_grade_point({"marks": 85})


# ---------- Parametrized coverage of all bands ----------

@pytest.mark.parametrize(
    "marks, expected",
    [
        (100, 4.0),
        (80, 4.0),
        (79, 3.75),
        (75, 3.75),
        (74, 3.5),
        (70, 3.5),
        (69, 3.25),
        (65, 3.25),
        (64, 3.0),
        (60, 3.0),
        (59, 2.75),
        (55, 2.75),
        (54, 2.5),
        (50, 2.5),
        (49, 2.25),
        (45, 2.25),
        (44, 2.0),
        (40, 2.0),
        (39, 0.0),
        (0, 0.0),
        (-5, None),
        (101, None),
    ],
)
def test_grade_point_table(marks, expected):
    assert assign_grade_point(marks) == expected
