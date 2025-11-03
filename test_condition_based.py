def ambos_pos(x, y):
    return x > 0 and y > 0

def test_ambos_pos():
    assert ambos_pos(2,3)
    assert not ambos_pos(-2,3)
    assert not ambos_pos(2,-3)