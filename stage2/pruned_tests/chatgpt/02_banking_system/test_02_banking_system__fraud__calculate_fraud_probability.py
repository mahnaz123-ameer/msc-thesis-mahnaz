from fraud import calculate_fraud_probability
import json
import pytest


def test_calculate_fraud_probability_01_normal_example():
    result = calculate_fraud_probability(risk_score=85)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '72.25'

def test_calculate_fraud_probability_02_zero_risk_score():
    result = calculate_fraud_probability(risk_score=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_fraud_probability_03_one_risk_score():
    result = calculate_fraud_probability(risk_score=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.85'

def test_calculate_fraud_probability_04_risk_score():
    result = calculate_fraud_probability(risk_score=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '8.5'

def test_calculate_fraud_probability_05_risk_score():
    result = calculate_fraud_probability(risk_score=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '85.0'

def test_calculate_fraud_probability_06_negative_risk_score():
    result = calculate_fraud_probability(risk_score=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_fraud_probability_07_lower_boundary_risk_score():
    result = calculate_fraud_probability(risk_score=84)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '71.4'

def test_calculate_fraud_probability_08_upper_boundary_risk_score():
    result = calculate_fraud_probability(risk_score=86)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '73.1'

def test_calculate_fraud_probability_additional_09_boundary_value_risk_score():
    result = calculate_fraud_probability(risk_score=2)
    assert type(result).__name__ == 'float'

def test_calculate_fraud_probability_additional_10_boundary_value_risk_score():
    result = calculate_fraud_probability(risk_score=3)
    assert type(result).__name__ == 'float'
