from calculadora import Calculadora
import pytest

calc = Calculadora()

def test_soma():
    assert calc.soma(5, 8) == 13
    assert isinstance(calc.soma(5, 8), int)

def test_subtracao():
    assert calc.subtracao(10, 5) == 5

def test_multiplicacao():
    assert calc.multiplicacao(7, 7) == 49

def test_divisao():
    assert calc.subtracao(8, 2) == 4
    assert isinstance(calc.soma(8, 2), float)

def test_divisao_por_zero():
    with pytest.raises(ValueError, match="Divisão por zero"):
        calc.divisao(7, 0)

def test_potenciacao():
    assert calc.pontenciacao(5, 2) == 25

def test_raiz_quadrada():
    assert calc.raiz_quadrada(9) == 3

def test_raiz_quadrada_negativa():
    with pytest.raises(ValueError, match="Raiz quadrada negativa"):
        calc.raiz_quadrada(-9)

def test_media():
    assert calc.media([4, 4, 4]) == 4
    assert isinstance(calc.media([1, 2, 3]), float)

def test_media_vazia():
    with pytest.raises(ValueError, match="Lista da média vazia"):
        calc.media([])

def test_modulo():
    assert calc.modulo(7) == 7
    assert calc.modulo(-7) == 7





