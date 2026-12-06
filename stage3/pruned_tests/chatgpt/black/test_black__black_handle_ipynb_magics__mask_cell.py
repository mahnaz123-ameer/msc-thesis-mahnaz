from black.handle_ipynb_magics import mask_cell
import json
import pytest


def test_mask_cell_01_normal_example():
    result = mask_cell(src='x = 1\n')
    assert type(result).__name__ == 'tuple'



def test_mask_cell_04_none_input_src():
    with pytest.raises(TypeError):
        mask_cell(src=None)






