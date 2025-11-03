def logica(x, y, z):
    return (x > 0 or y > 0) and z

casos = [
    (-1,-1,False,False), (-1,-1,True,False), 
    (-1,2,False,False), (-1,2,True,True), 
    (2,-1,False,False), (2,-1,True,True), 
    (2,2,False,False), (2,2,True,True)
]

def test_logica():
    for valor1, valor2, booleano, esperado in casos:
        resultado = logica(valor1, valor2, booleano)
        print(valor1, valor2, booleano, resultado)
        assert resultado == esperado