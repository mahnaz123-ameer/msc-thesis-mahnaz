import pytest
from interest import compare_fd_plans

def test_compare_fd_plans_normal(monkeypatch):
    # Mock calculate_fixed_deposit_maturity to control the output in tests
    import interest
    monkeypatch.setattr(
        interest,
        "calculate_fixed_deposit_maturity",
        lambda p, r, y, c: p * (1 + r * y)  # Simple mock logic
    )
    
    principal = 10000
    plans = [
        ("Plan A", 0.05, 1, 1),
        ("Plan B", 0.07, 1, 1),
        ("Plan C", 0.06, 1, 1)
    ]
    
    best_plan = compare_fd_plans(principal, plans)
    
    assert best_plan is not None
    assert best_plan["plan"] == "Plan B"
    assert best_plan["maturity"] == 10700.0
    assert best_plan["interest"] == 700.0

def test_compare_fd_plans_empty_plans(monkeypatch):
    import interest
    monkeypatch.setattr(
        interest,
        "calculate_fixed_deposit_maturity",
        lambda p, r, y, c: p * (1 + r * y)
    )
    
    assert compare_fd_plans(10000, []) is None

def test_compare_fd_plans_invalid_principal(monkeypatch):
    import interest
    monkeypatch.setattr(
        interest,
        "calculate_fixed_deposit_maturity",
        lambda p, r, y, c: p * (1 + r * y)
    )
    
    plans = [("Plan A", 0.05, 1, 1)]
    
    assert compare_fd_plans(0, plans) is None
    assert compare_fd_plans(-5000, plans) is None

def test_compare_fd_plans_all_plans_fail(monkeypatch):
    import interest
    # Mock to return None or falsy value for maturity
    monkeypatch.setattr(
        interest,
        "calculate_fixed_deposit_maturity",
        lambda p, r, y, c: None
    )
    
    plans = [("Plan A", 0.05, 1, 1), ("Plan B", 0.07, 1, 1)]
    
    assert compare_fd_plans(10000, plans) is None

def test_compare_fd_plans_some_plans_fail(monkeypatch):
    import interest
    # Mock that returns maturity for the second plan and None for the first
    def mock_maturity(p, r, y, c):
        if r == 0.05:
            return None
        return p * (1 + r * y)

    monkeypatch.setattr(interest, "calculate_fixed_deposit_maturity", mock_maturity)
    
    plans = [
        ("Plan A", 0.05, 1, 1),
        ("Plan B", 0.08, 1, 1)
    ]
    
    best_plan = compare_fd_plans(10000, plans)
    
    assert best_plan is not None
    assert best_plan["plan"] == "Plan B"
    assert best_plan["maturity"] == 10800.0
    assert best_plan["interest"] == 800.0
