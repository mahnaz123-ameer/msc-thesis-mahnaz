import pytest
from account import deposit

@pytest.fixture
def sample_accounts():
    return {
        "acc1": {
            "active": True,
            "frozen": False,
            "balance": 100.0,
            "transactions": []
        },
        "acc2": {
            "active": False,
            "frozen": False,
            "balance": 50.0,
            "transactions": []
        },
        "acc3": {
            "active": True,
            "frozen": True,
            "balance": 200.0,
            "transactions": []
        }
    }

def test_deposit_success(sample_accounts):
    success, message = deposit(sample_accounts, "acc1", 50.0)
    
    assert success is True
    assert message == "Deposited 50.0"
    assert sample_accounts["acc1"]["balance"] == 150.0
    assert sample_accounts["acc1"]["transactions"] == [("deposit", 50.0)]

def test_deposit_account_not_found(sample_accounts):
    success, message = deposit(sample_accounts, "nonexistent", 50.0)
    
    assert success is False
    assert message == "Account not found"

def test_deposit_account_closed(sample_accounts):
    success, message = deposit(sample_accounts, "acc2", 50.0)
    
    assert success is False
    assert message == "Account is closed"
    assert sample_accounts["acc2"]["balance"] == 50.0
    assert sample_accounts["acc2"]["transactions"] == []

def test_deposit_account_frozen(sample_accounts):
    success, message = deposit(sample_accounts, "acc3", 50.0)
    
    assert success is False
    assert message == "Account is frozen"
    assert sample_accounts["acc3"]["balance"] == 200.0
    assert sample_accounts["acc3"]["transactions"] == []

def test_deposit_zero_amount(sample_accounts):
    success, message = deposit(sample_accounts, "acc1", 0)
    
    assert success is False
    assert message == "Deposit amount must be positive"
    assert sample_accounts["acc1"]["balance"] == 100.0
    assert sample_accounts["acc1"]["transactions"] == []

def test_deposit_negative_amount(sample_accounts):
    success, message = deposit(sample_accounts, "acc1", -50.0)
    
    assert success is False
    assert message == "Deposit amount must be positive"
    assert sample_accounts["acc1"]["balance"] == 100.0
    assert sample_accounts["acc1"]["transactions"] == []
