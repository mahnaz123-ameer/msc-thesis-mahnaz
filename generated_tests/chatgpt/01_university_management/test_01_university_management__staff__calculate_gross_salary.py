from staff import calculate_gross_salary
import asyncio
import inspect


def test_calculate_gross_salary_case_1():
    result = calculate_gross_salary(basic_salary=50000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_gross_salary_case_2():
    result = calculate_gross_salary(basic_salary=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_gross_salary_case_3():
    result = calculate_gross_salary(basic_salary=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_gross_salary_case_4():
    result = calculate_gross_salary(basic_salary=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_gross_salary_case_5():
    result = calculate_gross_salary(basic_salary=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
