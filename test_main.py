from test import add

def test_add_positive_ num():
    assert add(2,3)==5

def  test_add_negative_num():
    assert add(-2,-3)==-5

def test_add_zero():
    assert add(5,0)==5        
