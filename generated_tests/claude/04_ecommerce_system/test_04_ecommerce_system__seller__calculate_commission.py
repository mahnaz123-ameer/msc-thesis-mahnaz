import pytest
from seller import calculate_commission


@pytest.mark.parametrize(
    "category, expected",
    [
        ("electronics", 80.0),
        ("clothing", 120.0),
        ("food", 50.0),
        ("beauty", 150.0),
        ("books", 100.0),
        ("home", 100.0),
        ("sports", 120.0),
    ],
)
def test_commission_known_categories(category, expected):
    assert calculate_commission(1000, category) == expected


def test_commission_unknown_category_uses_default():
    assert calculate_commission(1000, "toys") == 100.0


def test_commission_default_keyword_category():
    assert calculate_commission(1000, "default") == 100.0


def test_commission_category_case_insensitive():
    assert calculate_commission(1000, "ELECTRONICS") == 80.0
    assert calculate_commission(1000, "Beauty") == 150.0


def test_commission_zero_sale():
    assert calculate_commission(0, "electronics") == 0.0


def test_commission_rounded():
    assert calculate_commission(99.99, "electronics") == round(99.99 * 0.08, 2)


def test_commission_empty_category_uses_default():
    assert calculate_commission(200, "") == 20.0


def test_commission_negative_sale():
    assert calculate_commission(-100, "food") == -5.0


def test_commission_none_category_raises():
    with pytest.raises(AttributeError):
        calculate_commission(100, None)


def test_commission_non_string_category_raises():
    with pytest.raises(AttributeError):
        calculate_commission(100, 5)


def test_commission_string_sale_raises():
    with pytest.raises(TypeError):
        calculate_commission("100", "books")
