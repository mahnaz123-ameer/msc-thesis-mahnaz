import pytest
from seller import calculate_total_commission_earned


# Mocking calculate_commission implicitly or via monkeypatch if it's in the same module.
# Assuming calculate_commission is defined in the `seller` module.
# Let's write tests covering various scenarios based on the assumption of standard commission logic,
# or test how calculate_total_commission_earned aggregates sales records.
# Since calculate_commission is called inside, we can test with a monkeypatch if needed, 
# or rely on standard behavior if calculate_commission is part of seller.py.
# To be robust, let's patch `seller.calculate_commission` or test standard inputs assuming a known commission rate.
# Wait, since the prompt only provides `calculate_total_commission_earned`, let's check if `calculate_commission` is imported/available.
# If `calculate_commission` is in `seller.py`, we can use monkeypatch to control its return value and isolate `calculate_total_commission_earned`.

def test_calculate_total_commission_earned_normal(monkeypatch):
    # Mock calculate_commission to return 10% of the sale amount
    monkeypatch.setattr("seller.calculate_commission", lambda amount, cat: amount * 0.1)
    
    sellers = ["seller1", "seller2"]
    sales_records = [100.0, 200.0, 300.0]
    category = "electronics"
    
    # Total sales = 600.0, 10% commission = 60.0
    result = calculate_total_commission_earned(sellers, sales_records, category)
    assert result == 60.0


def test_calculate_total_commission_earned_empty_sales(monkeypatch):
    monkeypatch.setattr("seller.calculate_commission", lambda amount, cat: amount * 0.1)
    
    sellers = ["seller1"]
    sales_records = []
    category = "clothing"
    
    result = calculate_total_commission_earned(sellers, sales_records, category)
    assert result == 0.0


def test_calculate_total_commission_earned_rounding(monkeypatch):
    # Mock commission that results in floating point precision issues (e.g., 0.15 * 103.33)
    monkeypatch.setattr("seller.calculate_commission", lambda amount, cat: amount * 0.15)
    
    sellers = ["seller1"]
    sales_records = [33.33]
    category = "books"
    
    # 33.33 * 0.15 = 4.9995 -> rounded to 5.0
    result = calculate_total_commission_earned(sellers, sales_records, category)
    assert result == 5.0


def test_calculate_total_commission_earned_multiple_sellers_and_records(monkeypatch):
    # Mock a flat commission per item regardless of category for simplicity, or category-dependent
    def mock_commission(amount, cat):
        if cat == "premium":
            return amount * 0.2
        return cat == "standard" and amount * 0.1 or amount * 0.05

    monkeypatch.setattr("seller.calculate_commission", mock_commission)
    
    sellers = ["s1", "s2", "s3"]
    sales_records = [50.0, 150.0, 200.0]
    category = "premium"
    
    # 50*0.2 (10) + 150*0.2 (30) + 200*0.2 (40) = 80.0
    result = calculate_total_commission_earned(sellers, sales_records, category)
    assert result == 80.0


def test_calculate_total_commission_earned_invalid_sales_type(monkeypatch):
    # Test behavior when sales_records contains invalid types, expecting a TypeError from the commission calculator
    monkeypatch.setattr("seller.calculate_commission", lambda amount, cat: amount * 0.1)
    
    sellers = ["seller1"]
    sales_records = ["invalid_amount"]
    category = "electronics"
    
    with pytest.raises(TypeError):
        calculate_total_commission_earned(sellers, sales_records, category)


def test_calculate_total_commission_earned_empty_sellers(monkeypatch):
    # Even if sellers list is empty, the function currently iterates over sales_records.
    monkeypatch.setattr("seller.calculate_commission", lambda amount, cat: amount * 0.1)
    
    sellers = []
    sales_records = [100.0, 200.0]
    category = "home"
    
    result = calculate_total_commission_earned(sellers, sales_records, category)
    assert result == 30.0
