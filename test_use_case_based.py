def sacar(saldo, valor):
    if valor <= 0: raise ValueError()
    return saldo - valor if saldo >= valor else saldo

def test_sacar():
    assert sacar(100, 50) == 50
    assert sacar(40, 80) == 40