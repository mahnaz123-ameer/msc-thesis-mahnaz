import pytest
from patient import get_total_patients


def test_total_patients_multiple():
    patients = {
        "P1": {"name": "Ali", "age": 30},
        "P2": {"name": "Sara", "age": 25},
        "P3": {"name": "Omar", "age": 60},
    }
    assert get_total_patients(patients) == 3


def test_total_patients_single():
    assert get_total_patients({"P1": {"name": "Ali"}}) == 1


def test_total_patients_empty():
    assert get_total_patients({}) == 0


def test_total_patients_after_adding():
    patients = {"P1": {"name": "Ali"}}
    patients["P2"] = {"name": "Sara"}
    assert get_total_patients(patients) == 2


def test_total_patients_after_removing():
    patients = {"P1": {"name": "Ali"}, "P2": {"name": "Sara"}}
    del patients["P1"]
    assert get_total_patients(patients) == 1


def test_total_patients_large():
    patients = {f"P{i}": {"name": f"Patient {i}"} for i in range(1000)}
    assert get_total_patients(patients) == 1000


def test_total_patients_with_list_input():
    assert get_total_patients([{"name": "Ali"}, {"name": "Sara"}]) == 2


def test_total_patients_returns_int():
    assert isinstance(get_total_patients({"P1": {}}), int)


def test_total_patients_does_not_modify_input():
    patients = {"P1": {"name": "Ali"}}
    get_total_patients(patients)
    assert patients == {"P1": {"name": "Ali"}}


def test_total_patients_none_raises_type_error():
    with pytest.raises(TypeError):
        get_total_patients(None)


def test_total_patients_int_raises_type_error():
    with pytest.raises(TypeError):
        get_total_patients(5)
