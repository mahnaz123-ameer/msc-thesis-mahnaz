from fastapi._compat.shared import field_annotation_is_scalar
import asyncio
import inspect


def test_field_annotation_is_scalar_case_1():
    result = field_annotation_is_scalar(annotation=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
