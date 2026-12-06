from fastapi.encoders import generate_encoders_by_class_tuples
import asyncio
import inspect


def test_generate_encoders_by_class_tuples_case_1():
    result = generate_encoders_by_class_tuples(type_encoder_map={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'defaultdict'


def test_generate_encoders_by_class_tuples_case_2():
    result = generate_encoders_by_class_tuples(type_encoder_map={'key': 'value'})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'defaultdict'


def test_generate_encoders_by_class_tuples_case_3():
    result = generate_encoders_by_class_tuples(type_encoder_map={'__sample__': 1})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'defaultdict'
