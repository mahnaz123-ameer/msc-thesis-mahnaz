from rich.filesize import pick_unit_and_suffix
import json
import pytest


def test_pick_unit_and_suffix_01_normal_example():
    result = pick_unit_and_suffix(size=50, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'






def test_pick_unit_and_suffix_07_negative_size():
    result = pick_unit_and_suffix(size=-1, suffixes=['bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'], base=1024)
    assert type(result).__name__ == 'tuple'



def test_pick_unit_and_suffix_10_example_suffixes():
    result = pick_unit_and_suffix(size=50, suffixes=['hello'], base=1024)
    assert type(result).__name__ == 'tuple'
