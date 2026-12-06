from blackd import make_app
import asyncio
import inspect


def test_make_app_case_1():
    result = make_app()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Application'


def test_make_app_case_2():
    result = make_app(cors_allow_origins=['https://example.com'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Application'


def test_make_app_case_3():
    result = make_app(cors_allow_origins=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Application'


def test_make_app_case_4():
    result = make_app(cors_allow_origins=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Application'


def test_make_app_case_5():
    result = make_app(cors_allow_origins=['a', 'b'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Application'
