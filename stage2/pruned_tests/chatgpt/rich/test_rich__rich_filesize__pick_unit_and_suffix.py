from rich.filesize import pick_unit_and_suffix
import json
import pytest


def test_pick_unit_and_suffix_01_normal_example():
    result = pick_unit_and_suffix(size=50, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'

def test_pick_unit_and_suffix_02_from_the_library_s_tests_size():
    result = pick_unit_and_suffix(size=2048, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'

def test_pick_unit_and_suffix_03_example_size():
    result = pick_unit_and_suffix(size=10, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'

def test_pick_unit_and_suffix_04_zero_size():
    result = pick_unit_and_suffix(size=0, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'

def test_pick_unit_and_suffix_05_one_size():
    result = pick_unit_and_suffix(size=1, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'

def test_pick_unit_and_suffix_06_size():
    result = pick_unit_and_suffix(size=100, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'

def test_pick_unit_and_suffix_07_negative_size():
    result = pick_unit_and_suffix(size=-1, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'

def test_pick_unit_and_suffix_08_lower_boundary_size():
    result = pick_unit_and_suffix(size=49, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'

def test_pick_unit_and_suffix_09_upper_boundary_size():
    result = pick_unit_and_suffix(size=51, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'

def test_pick_unit_and_suffix_10_example_suffixes():
    result = pick_unit_and_suffix(size=50, suffixes=['hello'], base=1024)
    assert type(result).__name__ == 'tuple'
