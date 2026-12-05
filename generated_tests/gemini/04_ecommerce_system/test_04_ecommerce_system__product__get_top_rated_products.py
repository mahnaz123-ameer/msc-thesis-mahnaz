import pytest

from product import get_top_rated_products


def test_normal_sorting_and_limit(monkeypatch):
    products = {
        "p1": {"active": True},
        "p2": {"active": True},
        "p3": {"active": True},
    }
    ratings = {"p1": 3.5, "p2": 4.8, "p3": 4.2}
    monkeypatch.setattr(
        "product.get_average_rating",
        lambda prods, pid: ratings[pid],
    )

    result = get_top_rated_products(products, top_n=2)

    assert result == [("p2", 4.8), ("p3", 4.2)]


def test_excludes_inactive_products(monkeypatch):
    products = {
        "p1": {"active": True},
        "p2": {"active": False},
        "p3": {"active": True},
    }
    called_pids = []
    ratings = {"p1": 2.0, "p2": 5.0, "p3": 4.0}

    def fake_avg(prods, pid):
        called_pids.append(pid)
        return ratings[pid]

    monkeypatch.setattr("product.get_average_rating", fake_avg)

    result = get_top_rated_products(products, top_n=10)

    assert result == [("p3", 4.0), ("p1", 2.0)]
    assert called_pids == ["p1", "p3"]


def test_default_top_n_is_ten(monkeypatch):
    products = {f"p{i}": {"active": True} for i in range(12)}
    monkeypatch.setattr(
        "product.get_average_rating",
        lambda prods, pid: int(pid[1:]),
    )

    result = get_top_rated_products(products)

    assert len(result) == 10
    assert result[0] == ("p11", 11)
    assert result[-1] == ("p2", 2)


def test_top_n_larger_than_active_count(monkeypatch):
    products = {
        "p1": {"active": True},
        "p2": {"active": False},
    }
    monkeypatch.setattr("product.get_average_rating", lambda prods, pid: 4.5)

    result = get_top_rated_products(products, top_n=5)

    assert result == [("p1", 4.5)]


def test_tied_ratings_preserve_order(monkeypatch):
    products = {
        "p1": {"active": True},
        "p2": {"active": True},
        "p3": {"active": True},
    }
    monkeypatch.setattr("product.get_average_rating", lambda prods, pid: 4.0)

    result = get_top_rated_products(products, top_n=3)

    assert result == [("p1", 4.0), ("p2", 4.0), ("p3", 4.0)]


def test_empty_products():
    assert get_top_rated_products({}) == []


def test_all_inactive_products(monkeypatch):
    products = {
        "p1": {"active": False},
        "p2": {"active": False},
    }
    monkeypatch.setattr("product.get_average_rating", lambda prods, pid: 5.0)

    assert get_top_rated_products(products) == []


def test_top_n_zero(monkeypatch):
    products = {"p1": {"active": True}}
    monkeypatch.setattr("product.get_average_rating", lambda prods, pid: 5.0)

    assert get_top_rated_products(products, top_n=0) == []


def test_none_and_zero_ratings_handled(monkeypatch):
    products = {
        "p1": {"active": True},
        "p2": {"active": True},
        "p3": {"active": True},
    }
    ratings = {"p1": None, "p2": 3.0, "p3": 0}
    monkeypatch.setattr(
        "product.get_average_rating",
        lambda prods, pid: ratings[pid],
    )

    result = get_top_rated_products(products, top_n=3)

    assert result == [("p2", 3.0), ("p1", None), ("p3", 0)]


def test_negative_top_n_slices_list(monkeypatch):
    products = {
        "p1": {"active": True},
        "p2": {"active": True},
        "p3": {"active": True},
    }
    ratings = {"p1": 1.0, "p2": 3.0, "p3": 2.0}
    monkeypatch.setattr(
        "product.get_average_rating",
        lambda prods, pid: ratings[pid],
    )

    result = get_top_rated_products(products, top_n=-1)

    assert result == [("p2", 3.0), ("p3", 2.0)]


def test_top_n_none_returns_all(monkeypatch):
    products = {
        "p1": {"active": True},
        "p2": {"active": True},
    }
    ratings = {"p1": 2.0, "p2": 5.0}
    monkeypatch.setattr(
        "product.get_average_rating",
        lambda prods, pid: ratings[pid],
    )

    result = get_top_rated_products(products, top_n=None)

    assert result == [("p2", 5.0), ("p1", 2.0)]


def test_invalid_products_none_raises_type_error():
    with pytest.raises(TypeError):
        get_top_rated_products(None)


def test_invalid_products_list_raises_type_error():
    with pytest.raises(TypeError):
        get_top_rated_products([{"active": True}])


def test_missing_active_key_raises_key_error():
    with pytest.raises(KeyError):
        get_top_rated_products({"p1": {"name": "Widget"}})


def test_invalid_product_value_raises_type_error():
    with pytest.raises(TypeError):
        get_top_rated_products({"p1": None})


def test_invalid_top_n_type_raises_type_error(monkeypatch):
    products = {"p1": {"active": True}}
    monkeypatch.setattr("product.get_average_rating", lambda prods, pid: 4.0)

    with pytest.raises(TypeError):
        get_top_rated_products(products, top_n="2")
