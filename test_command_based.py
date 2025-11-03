def abs_val(x):
    return x if x >= 0 else -x

def test_abs_val():
    assert abs_val(5) == 5
    assert abs_val(-5) == 5