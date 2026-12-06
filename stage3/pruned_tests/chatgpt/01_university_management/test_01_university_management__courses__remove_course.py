from courses import remove_course
import asyncio
import inspect


def test_remove_course_case_1():
    result = remove_course(courses={}, course_id='COU001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'






