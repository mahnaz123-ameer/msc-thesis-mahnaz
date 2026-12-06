from courses import add_course
import json
import pytest


def test_add_course_01_normal_example():
    result = add_course(courses={}, course_id='COU001', name='Alice', credits=3)
    assert type(result).__name__ == 'tuple'

def test_add_course_02_none_input_courses():
    with pytest.raises(TypeError):
        add_course(courses=None, course_id='COU001', name='Alice', credits=3)

def test_add_course_03_unmatched_key_courses():
    result = add_course(courses={'__edge__': 1}, course_id='COU001', name='Alice', credits=3)
    assert type(result).__name__ == 'tuple'



def test_add_course_06_none_input_course_id():
    result = add_course(courses={}, course_id=None, name='Alice', credits=3)
    assert type(result).__name__ == 'tuple'




def test_add_course_10_none_input_name():
    result = add_course(courses={}, course_id='COU001', name=None, credits=3)
    assert type(result).__name__ == 'tuple'
