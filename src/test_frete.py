import pytest

from .frete import calcular_frete

@pytest.mark.parametrize("peso, esperado", [

(1, 10), (500, 10), (1000, 10),

(1001, 20), (2000, 20), (5000, 20),

(5001, 30), (6000, 30),

])
def test_faixas(peso, esperado):
    assert calcular_frete(peso) == esperado

@pytest.mark.parametrize("peso", [0, -1, 10001])
def test_peso_invalido(peso):
    with pytest.raises(ValueError):
        calcular_frete(peso)
