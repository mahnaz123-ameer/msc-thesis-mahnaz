import pytest
from billing import calculate_surgery_fee


@pytest.mark.parametrize(
    "surgery_type, expected_fee",
    [
        ("minor", 15000),
        ("moderate", 50000),
        ("major", 150000),
        ("emergency", 200000),
        ("cardiac", 500000),
    ],
)
def test_calculate_surgery_fee_normal_cases(surgery_type, expected_fee):
    """Test that valid surgery types return the correct fee."""
    assert calculate_surgery_fee(surgery_type) == expected_fee


@pytest.mark.parametrize(
    "invalid_surgery_type",
    [
        "brain surgery",
        "MINOR",
        "Moderate",
        "",
        "unknown",
        123,
        None,
    ],
)
def test_calculate_surgery_fee_invalid_inputs(invalid_surgery_type):
    """Test that invalid or unknown surgery types return None."""
    assert calculate_surgery_fee(invalid_surgery_type) is None
