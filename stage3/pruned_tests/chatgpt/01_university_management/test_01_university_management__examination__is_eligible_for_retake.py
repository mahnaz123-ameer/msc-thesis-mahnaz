from examination import is_eligible_for_retake
import json
import pytest


def test_is_eligible_for_retake_01_normal_example():
    result = is_eligible_for_retake(marks=39, retake_count=3)
    assert type(result).__name__ == 'tuple'

def test_is_eligible_for_retake_02_marks():
    result = is_eligible_for_retake(marks=85, retake_count=3)
    assert type(result).__name__ == 'tuple'





def test_is_eligible_for_retake_07_negative_marks():
    result = is_eligible_for_retake(marks=-1, retake_count=3)
    assert type(result).__name__ == 'tuple'



def test_is_eligible_for_retake_10_zero_retake_count():
    result = is_eligible_for_retake(marks=39, retake_count=0)
    assert type(result).__name__ == 'tuple'
