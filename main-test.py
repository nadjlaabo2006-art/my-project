
from main import addition

def test_addition():
    assert addition(5, 3) == 8

def test_addition_zero():
    assert addition(0, 0) == 0
