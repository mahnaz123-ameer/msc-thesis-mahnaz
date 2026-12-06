from flask.cli import load_dotenv
import pytest


def test_load_dotenv_01_baseline_example():
    result = load_dotenv()
    assert type(result).__name__ == 'bool'

def test_load_dotenv_02_sample_file_path():
    result = load_dotenv(path='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.txt')
    assert type(result).__name__ == 'bool'








def test_load_dotenv_10_string_edge_path():
    result = load_dotenv(path=None)
    assert type(result).__name__ == 'bool'









def test_load_dotenv_19_no_load_defaults():
    result = load_dotenv(load_defaults=False)
    assert type(result).__name__ == 'bool'

def test_load_dotenv_20_boolean_edge_load_defaults():
    result = load_dotenv(load_defaults=None)
    assert type(result).__name__ == 'bool'
