import pytest

from fraud import check_new_beneficiary_risk


@pytest.fixture
def known():
    return {
        "ACC001": ["BEN1", "BEN2"],
        "ACC002": [],
    }


def test_known_beneficiary_not_risky(known):
    assert check_new_beneficiary_risk("ACC001", "BEN1", known) is False


def test_second_known_beneficiary_not_risky(known):
    assert check_new_beneficiary_risk("ACC001", "BEN2", known) is False


def test_unknown_beneficiary_is_risky(known):
    assert check_new_beneficiary_risk("ACC001", "BEN3", known) is True


def test_account_with_empty_list_is_risky(known):
    assert check_new_beneficiary_risk("ACC002", "BEN1", known) is True


def test_unknown_account_is_risky(known):
    assert check_new_beneficiary_risk("ACC999", "BEN1", known) is True


def test_empty_known_beneficiaries_is_risky():
    assert check_new_beneficiary_risk("ACC001", "BEN1", {}) is True


def test_beneficiary_of_other_account_is_risky(known):
    known["ACC003"] = ["BEN9"]
    assert check_new_beneficiary_risk("ACC001", "BEN9", known) is True


def test_case_sensitive_beneficiary(known):
    assert check_new_beneficiary_risk("ACC001", "ben1", known) is True


def test_known_beneficiaries_as_set():
    assert check_new_beneficiary_risk("A", "B", {"A": {"B"}}) is False


def test_does_not_modify_known(known):
    snapshot = {k: list(v) for k, v in known.items()}
    check_new_beneficiary_risk("ACC001", "BEN3", known)
    check_new_beneficiary_risk("NEW", "BEN3", known)
    assert known == snapshot


def test_none_beneficiary_is_risky(known):
    assert check_new_beneficiary_risk("ACC001", None, known) is True


def test_known_beneficiaries_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        check_new_beneficiary_risk("ACC001", "BEN1", None)


def test_known_beneficiaries_list_raises_attribute_error():
    with pytest.raises(AttributeError):
        check_new_beneficiary_risk("ACC001", "BEN1", ["BEN1"])


def test_unhashable_account_id_raises_type_error(known):
    with pytest.raises(TypeError):
        check_new_beneficiary_risk(["ACC001"], "BEN1", known)
