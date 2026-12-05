from click.decorators import help_option
import json
import pytest


def test_help_option_01_normal_example():
    result = help_option()
    assert type(result).__name__ == 'function'

def test_help_option_02_one_value_param_decls():
    result = help_option('hello')
    assert type(result).__name__ == 'function'

def test_help_option_03_two_values_param_decls():
    result = help_option('hello', 'world')
    assert type(result).__name__ == 'function'

def test_help_option_04_single_element_param_decls():
    result = help_option(1)
    assert type(result).__name__ == 'function'

def test_help_option_05_duplicate_elements_param_decls():
    result = help_option(1, 1)
    assert type(result).__name__ == 'function'

def test_help_option_06_unmatched_key_kwargs():
    result = help_option(__edge__=1)
    assert type(result).__name__ == 'function'

def test_help_option_07_combined_boundary_inputs():
    result = help_option('hello', __edge__=1)
    assert type(result).__name__ == 'function'

def test_help_option_08_combined_boundary_inputs():
    result = help_option('hello', 'world', __edge__=1)
    assert type(result).__name__ == 'function'

def test_help_option_09_combined_boundary_inputs():
    result = help_option(1, __edge__=1)
    assert type(result).__name__ == 'function'

def test_help_option_10_combined_boundary_inputs():
    result = help_option(1, 1, __edge__=1)
    assert type(result).__name__ == 'function'
