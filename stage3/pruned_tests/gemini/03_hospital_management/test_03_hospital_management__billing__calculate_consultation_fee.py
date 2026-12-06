import pytest
from billing import calculate_consultation_fee


def test_calculate_consultation_fee_normal_general():
    # General practitioner, default duration (30 mins)
    assert calculate_consultation_fee("general") == 500


def test_calculate_consultation_fee_normal_specialist():
    # Specialist, default duration (30 mins)
    assert calculate_consultation_fee("specialist") == 1500


def test_calculate_consultation_fee_normal_senior_specialist():
    # Senior specialist, default duration (30 mins)
    assert calculate_consultation_fee("senior_specialist") == 3000


def test_calculate_consultation_fee_normal_professor():
    # Professor, default duration (30 mins)
    assert calculate_consultation_fee("professor") == 5000


def test_calculate_consultation_fee_explicit_default_duration():
    # Explicitly passing 30 mins
    assert calculate_consultation_fee("general", 30) == 500


def test_calculate_consultation_fee_shorter_duration():
    # Less than 30 mins should still charge base fee
    assert calculate_consultation_fee("general", 15) == 500
    assert calculate_consultation_fee("professor", 10) == 5000


def test_calculate_consultation_fee_extended_duration_single_block():
    # 45 mins: 30 base + 15 extra (1 extra 15-min block)
    # General base = 500, extra = 500 * 0.25 = 125 -> total = 625
    assert calculate_consultation_fee("general", 45) == 625


def test_calculate_consultation_fee_extended_duration_multiple_blocks():
    # 60 mins: 30 base + 30 extra (2 extra 15-min blocks)
    # Specialist base = 1500, extra per block = 1500 * 0.25 = 375. Two blocks = 750 -> total = 2250
    assert calculate_consultation_fee("specialist", 60) == 2250


def test_calculate_consultation_fee_extended_duration_partial_block():
    # 50 mins: 30 base + 20 extra. Integer division (50 - 30) // 15 = 1 block.
    # Professor base = 5000, 1 extra block = 5000 * 0.25 = 1250 -> total = 6250
    assert calculate_consultation_fee("professor", 50) == 6250


def test_calculate_consultation_fee_invalid_doctor_type():
    # Non-existent doctor type should return None
    assert calculate_consultation_fee("surgeon") is None
    assert calculate_consultation_fee("") is None
    assert calculate_consultation_fee(None) is None  # type: ignore


def test_calculate_consultation_fee_zero_negative_duration():
    # Edge cases with zero or negative durations should return base fee
    assert calculate_consultation_fee("general", 0) == 500
    assert calculate_consultation_fee("general", -15) == 500
