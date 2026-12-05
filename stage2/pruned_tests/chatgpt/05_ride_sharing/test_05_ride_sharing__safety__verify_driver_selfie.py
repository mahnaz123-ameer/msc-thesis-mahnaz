from safety import verify_driver_selfie
import asyncio
import inspect


def test_verify_driver_selfie_case_1():
    result = verify_driver_selfie(selfie_verified='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_verify_driver_selfie_case_2():
    result = verify_driver_selfie(selfie_verified='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_verify_driver_selfie_case_3():
    result = verify_driver_selfie(selfie_verified='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
