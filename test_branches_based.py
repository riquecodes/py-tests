def classifica(x):
    if x > 0: return "positivo"
    elif x == 0: return "zero"
    else: return "negativo"

def test_classifica():
    assert classifica(5) == "positivo"
    assert classifica(0) == "zero"
    assert classifica(-2) == "negativo"