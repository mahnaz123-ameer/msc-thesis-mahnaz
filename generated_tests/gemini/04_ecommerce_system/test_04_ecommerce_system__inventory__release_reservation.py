import pytest

from inventory import release_reservation


def test_release_existing_reservation_single_order():
    reservations = {"prod-1": {"order-1": 3}}
    result = release_reservation(reservations, "prod-1", "order-1")
    assert result == (True, "Reservation released")
    assert reservations == {"prod-1": {}}


def test_release_existing_reservation_preserves_other_orders_and_products():
    reservations = {
        "prod-1": {"order-1": 2, "order-2": 5},
        "prod-2": {"order-3": 1},
    }
    result = release_reservation(reservations, "prod-1", "order-1")
    assert result == (True, "Reservation released")
    assert reservations == {
        "prod-1": {"order-2": 5},
        "prod-2": {"order-3": 1},
    }


def test_release_multiple_reservations_sequentially():
    reservations = {"prod-1": {"order-1": 1, "order-2": 4}}
    assert release_reservation(reservations, "prod-1", "order-1") == (
        True,
        "Reservation released",
    )
    assert release_reservation(reservations, "prod-1", "order-2") == (
        True,
        "Reservation released",
    )
    assert reservations == {"prod-1": {}}


def test_release_same_reservation_twice_returns_not_found():
    reservations = {"prod-1": {"order-1": 2}}
    first = release_reservation(reservations, "prod-1", "order-1")
    second = release_reservation(reservations, "prod-1", "order-1")
    assert first == (True, "Reservation released")
    assert second == (False, "Reservation not found")
    assert reservations == {"prod-1": {}}


def test_release_from_empty_reservations():
    reservations = {}
    result = release_reservation(reservations, "prod-1", "order-1")
    assert result == (False, "Reservation not found")
    assert reservations == {}


def test_release_missing_product_id():
    reservations = {"prod-1": {"order-1": 2}}
    result = release_reservation(reservations, "prod-999", "order-1")
    assert result == (False, "Reservation not found")
    assert reservations == {"prod-1": {"order-1": 2}}


def test_release_product_with_empty_orders_dict():
    reservations = {"prod-1": {}}
    result = release_reservation(reservations, "prod-1", "order-1")
    assert result == (False, "Reservation not found")
    assert reservations == {"prod-1": {}}


def test_release_missing_order_id_for_existing_product():
    reservations = {"prod-1": {"order-1": 2}}
    result = release_reservation(reservations, "prod-1", "order-999")
    assert result == (False, "Reservation not found")
    assert reservations == {"prod-1": {"order-1": 2}}


def test_release_with_integer_and_zero_keys():
    reservations = {0: {0: 10, 1: 20}}
    result = release_reservation(reservations, 0, 0)
    assert result == (True, "Reservation released")
    assert reservations == {0: {1: 20}}


def test_release_with_empty_string_keys():
    reservations = {"": {"": 5}}
    result = release_reservation(reservations, "", "")
    assert result == (True, "Reservation released")
    assert reservations == {"": {}}


def test_release_with_none_keys():
    reservations = {None: {None: 1}}
    result = release_reservation(reservations, None, None)
    assert result == (True, "Reservation released")
    assert reservations == {None: {}}


def test_release_with_zero_or_none_reserved_quantity():
    reservations = {"prod-1": {"order-zero": 0, "order-none": None}}
    assert release_reservation(reservations, "prod-1", "order-zero") == (
        True,
        "Reservation released",
    )
    assert release_reservation(reservations, "prod-1", "order-none") == (
        True,
        "Reservation released",
    )
    assert reservations == {"prod-1": {}}


def test_release_none_reservations_raises_type_error():
    with pytest.raises(TypeError):
        release_reservation(None, "prod-1", "order-1")


def test_release_non_iterable_reservations_raises_type_error():
    with pytest.raises(TypeError):
        release_reservation(123, "prod-1", "order-1")


def test_release_list_reservations_raises_type_error():
    reservations = ["prod-1"]
    with pytest.raises(TypeError):
        release_reservation(reservations, "prod-1", "order-1")


def test_release_non_iterable_product_entry_raises_type_error():
    reservations = {"prod-1": None}
    with pytest.raises(TypeError):
        release_reservation(reservations, "prod-1", "order-1")


def test_release_immutable_product_entry_raises_type_error():
    reservations = {"prod-1": ("order-1",)}
    with pytest.raises(TypeError):
        release_reservation(reservations, "prod-1", "order-1")


def test_release_unhashable_product_id_raises_type_error():
    reservations = {"prod-1": {"order-1": 1}}
    with pytest.raises(TypeError):
        release_reservation(reservations, ["prod-1"], "order-1")


def test_release_unhashable_order_id_raises_type_error():
    reservations = {"prod-1": {"order-1": 1}}
    with pytest.raises(TypeError):
        release_reservation(reservations, "prod-1", ["order-1"])
