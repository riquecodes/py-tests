def verifica_pedido(quantidade, preco, cliente_vip):
    if quantidade > 10:
        if preco > 100:
            return "Desconto especial"
        else:
            return "Desconto padrão"
    else:
        if cliente_vip:
            return "Desconto VIP"
        else:
            return "Sem desconto"
        
def test_verifica_pedido():
    assert verifica_pedido(15, 150, False) == "Desconto especial"
    assert verifica_pedido(15, 80, False) == "Desconto padrão"
    assert verifica_pedido(5, 200, True) == "Desconto VIP"
    assert verifica_pedido(5, 50, False) == "Sem desconto"