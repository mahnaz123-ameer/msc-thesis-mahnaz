from mobile_banking import request_money
import asyncio
import inspect


def test_request_money_case_1():
    result = request_money(requests={'REQ-FRO001-TO001-1000': {'from': 'FRO001', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ--TO001-1000': {'from': '', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ-__missing__-TO001-1000': {'from': '__missing__', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ-FRO001--1000': {'from': 'FRO001', 'to': '', 'amount': 1000, 'note': '', 'status': 'pending'}}, from_id='FRO001', to_id='TO001', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_request_money_case_2():
    result = request_money(requests={'__sample__': 1, 'REQ-FRO001-TO001-1000': {'from': 'FRO001', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}}, from_id='FRO001', to_id='TO001', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_request_money_case_3():
    result = request_money(requests={'REQ-FRO001-TO001-1000': {'from': 'FRO001', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ--TO001-1000': {'from': '', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ-__missing__-TO001-1000': {'from': '__missing__', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ-FRO001--1000': {'from': 'FRO001', 'to': '', 'amount': 1000, 'note': '', 'status': 'pending'}}, from_id='', to_id='TO001', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_request_money_case_4():
    result = request_money(requests={'REQ-FRO001-TO001-1000': {'from': 'FRO001', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ--TO001-1000': {'from': '', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ-__missing__-TO001-1000': {'from': '__missing__', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ-FRO001--1000': {'from': 'FRO001', 'to': '', 'amount': 1000, 'note': '', 'status': 'pending'}}, from_id='__missing__', to_id='TO001', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_request_money_case_5():
    result = request_money(requests={'REQ-FRO001-TO001-1000': {'from': 'FRO001', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ--TO001-1000': {'from': '', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ-__missing__-TO001-1000': {'from': '__missing__', 'to': 'TO001', 'amount': 1000, 'note': '', 'status': 'pending'}, 'REQ-FRO001--1000': {'from': 'FRO001', 'to': '', 'amount': 1000, 'note': '', 'status': 'pending'}}, from_id='FRO001', to_id='', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
