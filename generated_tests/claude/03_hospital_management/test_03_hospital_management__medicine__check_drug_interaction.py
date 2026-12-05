import pytest
from medicine import check_drug_interaction


@pytest.fixture
def interaction_db():
    return {
        ("aspirin", "warfarin"): "Increased bleeding risk",
        ("ibuprofen", "lisinopril"): "Reduced antihypertensive effect",
    }


def test_known_interaction_in_sorted_order(interaction_db):
    assert check_drug_interaction("aspirin", "warfarin", interaction_db) is True


def test_known_interaction_in_reverse_order(interaction_db):
    assert check_drug_interaction("warfarin", "aspirin", interaction_db) is True


def test_second_known_interaction(interaction_db):
    assert check_drug_interaction("lisinopril", "ibuprofen", interaction_db) is True


def test_no_interaction(interaction_db):
    assert check_drug_interaction("aspirin", "paracetamol", interaction_db) is False


def test_empty_db_returns_false():
    assert check_drug_interaction("aspirin", "warfarin", {}) is False


def test_db_as_set_of_pairs():
    db = {("aspirin", "warfarin")}
    assert check_drug_interaction("warfarin", "aspirin", db) is True


def test_db_as_list_of_pairs():
    db = [("aspirin", "warfarin")]
    assert check_drug_interaction("aspirin", "warfarin", db) is True


def test_unsorted_key_in_db_not_found():
    db = {("warfarin", "aspirin"): "bleeding"}
    assert check_drug_interaction("aspirin", "warfarin", db) is False


def test_same_drug_twice():
    db = {("aspirin", "aspirin"): "duplicate"}
    assert check_drug_interaction("aspirin", "aspirin", db) is True


def test_case_sensitive(interaction_db):
    assert check_drug_interaction("Aspirin", "Warfarin", interaction_db) is False


def test_returns_bool(interaction_db):
    assert isinstance(check_drug_interaction("aspirin", "warfarin", interaction_db), bool)


def test_mixed_types_raise_type_error(interaction_db):
    with pytest.raises(TypeError):
        check_drug_interaction("aspirin", 5, interaction_db)


def test_none_drug_with_string_raises_type_error(interaction_db):
    with pytest.raises(TypeError):
        check_drug_interaction(None, "aspirin", interaction_db)


def test_none_db_raises_type_error():
    with pytest.raises(TypeError):
        check_drug_interaction("aspirin", "warfarin", None)
