def dentro_intervalo(x):
    return 1 <= x <= 10

def test_dentro_intervalo():
    for valor, esperado in [(0, False), (1, True), (10, True), (11, False)]:
        resultado = dentro_intervalo(valor)
        print(valor, resultado)
        assert resultado == esperado