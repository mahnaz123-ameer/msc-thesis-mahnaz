import pytest

from fees import calculate_merit_scholarship_percent


# ---------- Normal cases (one value inside each band) ----------

def test_cgpa_in_full_scholarship_band_returns_100():
    assert calculate_merit_scholarship_percent(3.9) == 100


def test_cgpa_in_75_percent_band_returns_75():
    assert calculate_merit_scholarship_percent(3.6) == 75


def test_cgpa_in_50_percent_band_returns_50():
    assert calculate_merit_scholarship_percent(3.3) == 50


def test_cgpa_in_25_percent_band_returns_25():
    assert calculate_merit_scholarship_percent(3.1) == 25


def test_cgpa_below_3_returns_0():
    assert calculate_merit_scholarship_percent(2.5) == 0


def test_integer_cgpa_is_accepted():
    assert calculate_merit_scholarship_percent(3) == 25
    assert calculate_merit_scholarship_percent(2) == 0


# ---------- Edge cases: exact thresholds ----------

def test_exact_threshold_3_75_returns_100():
    assert calculate_merit_scholarship_percent(3.75) == 100


def test_exact_threshold_3_5_returns_75():
    assert calculate_merit_scholarship_percent(3.5) == 75


def test_exact_threshold_3_25_returns_50():
    assert calculate_merit_scholarship_percent(3.25) == 50


def test_exact_threshold_3_0_returns_25():
    assert calculate_merit_scholarship_percent(3.0) == 25


# ---------- Edge cases: just below thresholds ----------

def test_just_below_3_75_returns_75():
    assert calculate_merit_scholarship_percent(3.749) == 75


def test_just_below_3_5_returns_50():
    assert calculate_merit_scholarship_percent(3.499) == 50


def test_just_below_3_25_returns_25():
    assert calculate_merit_scholarship_percent(3.249) == 25


def test_just_below_3_0_returns_0():
    assert calculate_merit_scholarship_percent(2.999) == 0


# ---------- Edge cases: valid range limits ----------

def test_maximum_cgpa_4_0_returns_100():
    assert calculate_merit_scholarship_percent(4.0) == 100


def test_minimum_cgpa_0_returns_0():
    assert calculate_merit_scholarship_percent(0) == 0
    assert calculate_merit_scholarship_percent(0.0) == 0


# ---------- Out-of-range inputs ----------

def test_negative_cgpa_returns_none():
    assert calculate_merit_scholarship_percent(-0.01) is None
    assert calculate_merit_scholarship_percent(-1) is None


def test_cgpa_above_4_returns_none():
    assert calculate_merit_scholarship_percent(4.01) is None
    assert calculate_merit_scholarship_percent(5) is None


def test_very_large_and_very_small_values_return_none():
    assert calculate_merit_scholarship_percent(float("inf")) is None
    assert calculate_merit_scholarship_percent(float("-inf")) is None


# ---------- Invalid input types ----------

def test_string_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_merit_scholarship_percent("3.5")


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_merit_scholarship_percent(None)


def test_list_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_merit_scholarship_percent([3.5])


# ---------- Parametrized coverage of all bands ----------

@pytest.mark.parametrize(
    "cgpa, expected",
    [
        (4.0, 100),
        (3.8, 100),
        (3.75, 100),
        (3.74, 75),
        (3.5, 75),
        (3.49, 50),
        (3.25, 50),
        (3.24, 25),
        (3.0, 25),
        (2.99, 0),
        (1.0, 0),
        (0.0, 0),
        (-0.1, None),
        (4.1, None),
    ],
)
def test_scholarship_percent_table(cgpa, expected):
    assert calculate_merit_scholarship_percent(cgpa) == expected
