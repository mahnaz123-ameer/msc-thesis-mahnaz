from flask.sansio.scaffold import find_package
import json
import pytest


def test_find_package_01_normal_example():
    result = find_package(import_name='hello')
    assert type(result).__name__ == 'tuple'




def test_find_package_05_none_input_import_name():
    with pytest.raises(AttributeError):
        find_package(import_name=None)





