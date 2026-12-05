from safety import resolve_sos
import asyncio
import inspect


def test_resolve_sos_case_1():
    result = resolve_sos(sos_alerts={'ALE001': {'resolved': True, 'status': 'resolved', 'resolution': '__missing__'}}, alert_id='ALE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_resolve_sos_case_2():
    result = resolve_sos(sos_alerts={}, alert_id='ALE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_resolve_sos_case_3():
    result = resolve_sos(sos_alerts={'ALE001': {'resolved': True, 'status': 'resolved', 'resolution': '__missing__'}}, alert_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_resolve_sos_case_4():
    result = resolve_sos(sos_alerts={'ALE001': {'resolved': True, 'status': 'resolved', 'resolution': '__missing__'}}, alert_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_resolve_sos_case_5():
    result = resolve_sos(sos_alerts={'ALE001': {'resolved': True, 'status': 'resolved', 'resolution': '__missing__'}}, alert_id='ALE001', resolution_note='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
