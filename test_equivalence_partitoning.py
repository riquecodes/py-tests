def valida_idade(idade):
    return 18 <= idade <= 59

def test_valida_idade():
    assert not valida_idade(10)
    assert valida_idade(25)
    assert not valida_idade(70)