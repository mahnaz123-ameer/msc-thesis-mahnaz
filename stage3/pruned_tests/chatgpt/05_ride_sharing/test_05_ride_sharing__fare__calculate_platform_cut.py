from fare import calculate_platform_cut
import asyncio
import inspect




def test_calculate_platform_cut_case_2():
    result = calculate_platform_cut(fare=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_platform_cut_case_3():
    result = calculate_platform_cut(fare=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'




