from rider import increment_ride_count


def test_increment_ride_count_success():
    riders = {1: {"total_rides": 5}}
    success, message = increment_ride_count(riders, 1)
    
    assert success is True
    assert message == "Ride count updated"
    assert riders[1]["total_rides"] == 6


def test_increment_ride_count_zero_rides():
    riders = {42: {"total_rides": 0}}
    success, message = increment_ride_count(riders, 42)
    
    assert success is True
    assert message == "Ride count updated"
    assert riders[42]["total_rides"] == 1


def test_increment_ride_count_rider_not_found():
    riders = {1: {"total_rides": 5}}
    success, message = increment_ride_count(riders, 999)
    
    assert success is False
    assert message == "Rider not found"
    assert riders[1]["total_rides"] == 5


def test_increment_ride_count_empty_dictionary():
    riders = {}
    success, message = increment_ride_count(riders, 1)
    
    assert success is False
    assert message == "Rider not found"
    assert riders == {}


def test_increment_ride_count_string_rider_id():
    riders = {"abc": {"total_rides": 2}}
    success, message = increment_ride_count(riders, "abc")
    
    assert success is True
    assert message == "Ride count updated"
    assert riders["abc"]["total_rides"] == 3
