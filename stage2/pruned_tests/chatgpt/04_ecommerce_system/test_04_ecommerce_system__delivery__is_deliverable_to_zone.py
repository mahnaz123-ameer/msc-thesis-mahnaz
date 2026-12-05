from delivery import is_deliverable_to_zone
import asyncio
import inspect


def test_is_deliverable_to_zone_case_1():
    result = is_deliverable_to_zone(zones_served=['sample'], target_zone='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_deliverable_to_zone_case_2():
    result = is_deliverable_to_zone(zones_served=[], target_zone='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_deliverable_to_zone_case_3():
    result = is_deliverable_to_zone(zones_served=['sample'], target_zone='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_deliverable_to_zone_case_4():
    result = is_deliverable_to_zone(zones_served=['sample'], target_zone='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
