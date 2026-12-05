import pytest
from fees import get_defaulters


def test_normal_case():
    payments = {
        "S001": {"Fall2023": 500},
        "S002": {"Fall2023": 1000},
        "S003": {"Spring2023": 500}
    }
    students = ["S001", "S002", "S003"]
    semester = "Fall2023"
    required_amount = 1000

    result = get_defaulters(payments, students, semester, required_amount)
    
    # S001 paid 500 (defaulter by 500)
    # S002 paid 1000 (not a defaulter)
    # S003 paid 0 for Fall2023 (defaulter by 1000)
    expected = [
        ("S001", 500, 500),
        ("S003", 0, 1000)
    ]
    assert result == expected


def test_all_defaulters():
    payments = {
        "S001": {"Fall2023": 100},
        "S002": {}
    }
    students = ["S001", "S002"]
    semester = "Fall2023"
    required_amount = 500

    result = get_defaulters(payments, students, semester, required_amount)
    expected = [
        ("S001", 100, 400),
        ("S002", 0, 500)
    ]
    assert result == expected


def test_no_defaulters():
    payments = {
        "S001": {"Fall2023": 1000},
        "S002": {"Fall2023": 1500}
    }
    students = ["S001", "S002"]
    semester = "Fall2023"
    required_amount = 1000

    result = get_defaulters(payments, students, semester, required_amount)
    assert result == []


def test_empty_students_list():
    payments = {"S001": {"Fall2023": 500}}
    students = []
    semester = "Fall2023"
    required_amount = 1000

    result = get_defaulters(payments, students, semester, required_amount)
    assert result == []


def test_empty_payments_dict():
    payments = {}
    students = ["S001", "S002"]
    semester = "Fall2023"
    required_amount = 500

    result = get_defaulters(payments, students, semester, required_amount)
    expected = [
        ("S001", 0, 500),
        ("S002", 0, 500)
    ]
    assert result == expected


def test_exact_payment_amount():
    payments = {"S001": {"Fall2023": 1000}}
    students = ["S001"]
    semester = "Fall2023"
    required_amount = 1000

    result = get_defaulters(payments, students, semester, required_amount)
    assert result == []


def test_overpayment():
    payments = {"S001": {"Fall2023": 1500}}
    students = ["S001"]
    semester = "Fall2023"
    required_amount = 1000

    result = get_defaulters(payments, students, semester, required_amount)
    assert result == []
