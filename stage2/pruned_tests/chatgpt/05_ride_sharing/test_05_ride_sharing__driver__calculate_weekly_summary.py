from driver import calculate_weekly_summary
import json
import pytest


def test_calculate_weekly_summary_01_normal_example():
    result = calculate_weekly_summary(rides_this_week=10, earnings_this_week=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"rides": 10, "earnings": 10, "avg_per_ride": 1.0}'

def test_calculate_weekly_summary_02_zero_rides_this_week():
    result = calculate_weekly_summary(rides_this_week=0, earnings_this_week=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"rides": 0, "earnings": 10, "avg_per_ride": 0}'

def test_calculate_weekly_summary_03_one_rides_this_week():
    result = calculate_weekly_summary(rides_this_week=1, earnings_this_week=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"rides": 1, "earnings": 10, "avg_per_ride": 10.0}'

def test_calculate_weekly_summary_04_rides_this_week():
    result = calculate_weekly_summary(rides_this_week=100, earnings_this_week=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"rides": 100, "earnings": 10, "avg_per_ride": 0.1}'

def test_calculate_weekly_summary_05_negative_rides_this_week():
    result = calculate_weekly_summary(rides_this_week=-1, earnings_this_week=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_weekly_summary_06_lower_boundary_rides_this_week():
    result = calculate_weekly_summary(rides_this_week=9, earnings_this_week=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"rides": 9, "earnings": 10, "avg_per_ride": 1.11}'

def test_calculate_weekly_summary_07_upper_boundary_rides_this_week():
    result = calculate_weekly_summary(rides_this_week=11, earnings_this_week=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"rides": 11, "earnings": 10, "avg_per_ride": 0.91}'

def test_calculate_weekly_summary_08_zero_earnings_this_week():
    result = calculate_weekly_summary(rides_this_week=10, earnings_this_week=0)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"rides": 10, "earnings": 0, "avg_per_ride": 0.0}'

def test_calculate_weekly_summary_09_one_earnings_this_week():
    result = calculate_weekly_summary(rides_this_week=10, earnings_this_week=1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"rides": 10, "earnings": 1, "avg_per_ride": 0.1}'

def test_calculate_weekly_summary_10_earnings_this_week():
    result = calculate_weekly_summary(rides_this_week=10, earnings_this_week=100)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"rides": 10, "earnings": 100, "avg_per_ride": 10.0}'
