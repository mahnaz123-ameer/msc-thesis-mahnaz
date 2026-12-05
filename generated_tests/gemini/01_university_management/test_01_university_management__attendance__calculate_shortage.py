import pytest
from attendance import calculate_shortage

# Mocking the helper functions if they are imported or expected within the module's scope.
# Since the prompt implies `calculate_shortage` uses `get_total_classes` and `get_present_count`,
# we should ensure they are available in the module or monkeypatch them if needed. 
# However, standard practice for testing modules with internal dependencies is either 
# letting them resolve or patching them. Let's patch them using pytest's monkeypatch fixture 
# to keep tests robust and isolated.

@pytest.fixture(autouse=True)
def mock_helpers(monkeypatch):
    # We can define mock behavior or let the module's actual functions run if they exist.
    # To be safe, we will define expected behavior based on standard attendance records format:
    # Let's assume records format is: records[student_id][course_id] = [list of statuses] or similar,
    # or we can mock get_total_classes and get_present_count directly if they are part of `attendance`.
    
    import attendance
    
    # If get_total_classes and get_present_count are defined in ` attendance`, 
    # we can mock them to make testing `calculate_shortage` deterministic.
    if not hasattr(attendance, 'get_total_classes'):
        monkeypatch.setattr(attendance, 'get_total_classes', lambda r, s, c: len(r[s][c]))
    if not hasattr(attendance, 'get_present_count'):
        monkeypatch.setattr(attendance, 'get_present_count', lambda r, s, c: sum(1 for status in r[s][c] if status == 'Present'))


def test_student_not_found():
    records = {}
    assert calculate_shortage(records, "S1", "C1") == 0


def test_course_not_found():
    records = {"S1": {}}
    assert calculate_shortage(records, "S1", "C1") == 0


def test_already_eligible(monkeypatch):
    import attendance
    records = {"S1": {"C1": ["Present", "Present", "Present", "Present"]}}
    monkeypatch.setattr(attendance, 'get_total_classes', lambda r, s, c: 4)
    monkeypatch.setattr(attendance, 'get_present_count', lambda r, s, c: 4)
    
    # 100% attendance, min 75%, shortage should be 0
    assert calculate_shortage(records, "S1", "C1", min_percent=75) == 0


def test_shortage_calculation(monkeypatch):
    import attendance
    records = {"S1": {"C1": ["Present", "Absent", "Absent", "Absent"]}}
    monkeypatch.setattr(attendance, 'get_total_classes', lambda r, s, c: 4)
    monkeypatch.setattr(attendance, 'get_present_count', lambda r, s, c: 1)
    
    # Total = 4, min_percent = 75% -> required = 3. Present = 1. Shortage = 2.
    assert calculate_shortage(records, "S1", "C1", min_percent=75) == 2


def test_shortage_rounding(monkeypatch):
    import attendance
    records = {"S1": {"C1": []}}
    monkeypatch.setattr(attendance, 'get_total_classes', lambda r, s, c: 10)
    monkeypatch.setattr(attendance, 'get_present_count', lambda r, s, c: 6)
    
    # Total = 10, min_percent = 75% -> required = 7.5. Present = 6. Shortage = 1.5 -> rounds to 2.
    assert calculate_shortage(records, "S1", "C1", min_percent=75) == 2


def test_custom_min_percent(monkeypatch):
    import attendance
    records = {"S1": {"C1": []}}
    monkeypatch.setattr(attendance, 'get_total_classes', lambda r, s, c: 10)
    monkeypatch.setattr(attendance, 'get_present_count', lambda r, s, c: 3)
    
    # Total = 10, min_percent = 50% -> required = 5. Present = 3. Shortage = 2.
    assert calculate_shortage(records, "S1", "C1", min_percent=50) == 2


def test_zero_total_classes(monkeypatch):
    import attendance
    records = {"S1": {"C1": []}}
    monkeypatch.setattr(attendance, 'get_total_classes', lambda r, s, c: 0)
    monkeypatch.setattr(attendance, 'get_present_count', lambda r, s, c: 0)
    
    assert calculate_shortage(records, "S1", "C1", min_percent=75) == 0
