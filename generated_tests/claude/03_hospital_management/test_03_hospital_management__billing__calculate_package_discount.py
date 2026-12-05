import pytest
from billing import calculate_package_discount


@pytest.fixture
def bill():
    return {
        "bill_id": "B1",
        "patient_id": "P1",
        "items": [{"description": "Consultation", "amount": 1000}],
        "total": 1000,
        "discount": 0,
        "paid": False,
    }


@pytest.mark.parametrize("package", ["maternity", "cardiac_care", "cancer_care", "wellness"])
def test_valid_package_returns_result(bill, package):
    result = calculate_package_discount(bill, package)
    assert result is not None


def test_maternity_package_returns_result(bill):
    assert calculate_package_discount(bill, "maternity") is not None


def test_cancer_care_package_returns_result(bill):
    assert calculate_package_discount(bill, "cancer_care") is not None


def test_unknown_package_returns_none(bill):
    assert calculate_package_discount(bill, "dental") is None


def test_empty_package_name_returns_none(bill):
    assert calculate_package_discount(bill, "") is None


def test_package_name_is_case_sensitive(bill):
    assert calculate_package_discount(bill, "Maternity") is None
    assert calculate_package_discount(bill, "WELLNESS") is None


def test_package_name_with_whitespace_returns_none(bill):
    assert calculate_package_discount(bill, " maternity ") is None


def test_none_package_name_returns_none(bill):
    assert calculate_package_discount(bill, None) is None


def test_numeric_package_name_returns_none(bill):
    assert calculate_package_discount(bill, 15) is None


def test_unknown_package_does_not_modify_bill(bill):
    before = dict(bill)
    calculate_package_discount(bill, "unknown_package")
    assert bill == before


def test_unhashable_package_name_raises_type_error(bill):
    with pytest.raises(TypeError):
        calculate_package_discount(bill, ["maternity"])
