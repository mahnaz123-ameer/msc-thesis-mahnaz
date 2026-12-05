import pytest
from unittest.mock import patch
from seller import add_sale

@pytest.fixture
def sample_sellers():
    return {
        "s1": {
            "total_sales": 0,
            "total_revenue": 0.0,
            "pending_payout": 0.0
        },
        "s2": {
            "total_sales": 5,
            "total_revenue": 500.0,
            "pending_payout": 200.0
        }
    }

@patch("seller.calculate_seller_payout")
def test_add_sale_success_new_seller(mock_calc_payout, sample_sellers):
    mock_calc_payout.return_value = 15.0
    
    success, message = add_sale(sample_sellers, "s1", 100.0, "electronics")
    
    assert success is True
    assert message == "Sale recorded. Payout: 15.0"
    assert sample_sellers["s1"]["total_sales"] == 1
    assert sample_sellers["s1"]["total_revenue"] == 100.0
    assert sample_sellers["s1"]["pending_payout"] == 15.0
    mock_calc_payout.assert_called_once_with(100.0, "electronics")

@patch("seller.calculate_seller_payout")
def test_add_sale_success_existing_sales(mock_calc_payout, sample_sellers):
    mock_calc_payout.return_value = 40.0
    
    success, message = add_sale(sample_sellers, "s2", 200.0, "books")
    
    assert success is True
    assert message == "Sale recorded. Payout: 40.0"
    assert sample_sellers["s2"]["total_sales"] == 6
    assert sample_sellers["s2"]["total_revenue"] == 700.0
    assert sample_sellers["s2"]["pending_payout"] == 240.0
    mock_calc_payout.assert_called_once_with(200.0, "books")

def test_add_sale_seller_not_found(sample_sellers):
    success, message = add_sale(sample_sellers, "non_existent", 100.0, "electronics")
    
    assert success is False
    assert message == "Seller not found"
    # Ensure dictionary was not modified
    assert sample_sellers["s1"]["total_sales"] == 0

@patch("seller.calculate_seller_payout")
def test_add_sale_edge_case_zero_amount(mock_calc_payout, sample_sellers):
    mock_calc_payout.return_value = 0.0
    
    success, message = add_sale(sample_sellers, "s1", 0.0, "misc")
    
    assert success is True
    assert message == "Sale recorded. Payout: 0.0"
    assert sample_sellers["s1"]["total_sales"] == 1
    assert sample_sellers["s1"]["total_revenue"] == 0.0
    assert sample_sellers["s1"]["pending_payout"] == 0.0

@patch("seller.calculate_seller_payout")
def test_add_sale_edge_case_negative_amount(mock_calc_payout, sample_sellers):
    # Depending on business logic, negative amounts might be refunds, tested as handled by the function
    mock_calc_payout.return_value = -5.0
    
    success, message = add_sale(sample_sellers, "s1", -50.0, "clothing")
    
    assert success is True
    assert message == "Sale recorded. Payout: -5.0"
    assert sample_sellers["s1"]["total_sales"] == 1
    assert sample_sellers["s1"]["total_revenue"] == -50.0
    assert sample_sellers["s1"]["pending_payout"] == -5.0
