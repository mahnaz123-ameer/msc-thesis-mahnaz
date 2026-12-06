import pytest
from inventory import release_reservation


def test_release_existing_reservation():
    reservations = {"p1": {"o1": 2, "o2": 3}}
    ok, msg = release_reservation(reservations, "p1", "o1")
    assert ok is True
    assert msg == "Reservation released"
    assert reservations == {"p1": {"o2": 3}}


def test_release_last_reservation_leaves_empty_product_entry():
    reservations = {"p1": {"o1": 2}}
    ok, _ = release_reservation(reservations, "p1", "o1")
    assert ok is True
    assert reservations == {"p1": {}}


def test_unknown_product():
    reservations = {"p1": {"o1": 2}}
    assert release_reservation(reservations, "p2", "o1") == (False, "Reservation not found")
    assert reservations == {"p1": {"o1": 2}}


def test_unknown_order():
    reservations = {"p1": {"o1": 2}}
    assert release_reservation(reservations, "p1", "o9") == (False, "Reservation not found")
    assert reservations == {"p1": {"o1": 2}}


def test_empty_reservations():
    assert release_reservation({}, "p1", "o1") == (False, "Reservation not found")


def test_release_twice_second_fails():
    reservations = {"p1": {"o1": 2}}
    assert release_reservation(reservations, "p1", "o1")[0] is True
    assert release_reservation(reservations, "p1", "o1") == (False, "Reservation not found")


def test_other_products_untouched():
    reservations = {"p1": {"o1": 2}, "p2": {"o1": 5}}
    release_reservation(reservations, "p1", "o1")
    assert reservations["p2"] == {"o1": 5}


def test_none_reservations_raises():
    with pytest.raises(TypeError):
        release_reservation(None, "p1", "o1")
