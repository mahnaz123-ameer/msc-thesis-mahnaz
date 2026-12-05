from driver import register_driver
import asyncio
import inspect


def test_register_driver_case_1():
    result = register_driver(drivers={'DRI001': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}, '': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}, '__missing__': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}}, driver_id='DRI001', name='Alice', phone='01700000000', vehicle_type='standard', vehicle_number='sample', license_number='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_register_driver_case_2():
    result = register_driver(drivers={'__sample__': 1, 'DRI001': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}}, driver_id='DRI001', name='Alice', phone='01700000000', vehicle_type='standard', vehicle_number='sample', license_number='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_register_driver_case_3():
    result = register_driver(drivers={'DRI001': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}, '': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}, '__missing__': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}}, driver_id='', name='Alice', phone='01700000000', vehicle_type='standard', vehicle_number='sample', license_number='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_register_driver_case_4():
    result = register_driver(drivers={'DRI001': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}, '': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}, '__missing__': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}}, driver_id='__missing__', name='Alice', phone='01700000000', vehicle_type='standard', vehicle_number='sample', license_number='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_register_driver_case_5():
    result = register_driver(drivers={'DRI001': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}, '': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}, '__missing__': {'name': 'Alice', 'phone': '01700000000', 'vehicle_type': 'standard', 'vehicle_number': 'sample', 'license_number': 'sample', 'verified': False, 'active': False, 'online': False, 'total_earnings': 0, 'total_rides': 0, 'rating': [], 'balance': 0}}, driver_id='DRI001', name='', phone='01700000000', vehicle_type='standard', vehicle_number='sample', license_number='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
