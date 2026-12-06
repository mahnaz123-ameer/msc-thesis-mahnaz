from click._compat import is_ascii_encoding
import asyncio
import inspect




def test_is_ascii_encoding_case_2():
    result = is_ascii_encoding(encoding='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


