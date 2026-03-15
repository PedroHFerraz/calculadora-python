"""Testes unitários da calculadora."""

import math
import pytest

from src import (
    somar, subtrair, multiplicar, dividir,
    potencia, raiz_quadrada, porcentagem,
    seno, cosseno, tangente,
    logaritmo, logaritmo_natural, fatorial,
    formatar_numero,
    DivisaoPorZero, ValorInvalido, Registro,
)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Operações básicas
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestBasicas:
    def test_soma(self):
        assert somar(2, 3) == 5
        assert somar(-1, 1) == 0
        assert somar(0.1, 0.2) == pytest.approx(0.3)

    def test_subtracao(self):
        assert subtrair(10, 4) == 6
        assert subtrair(0, 5) == -5

    def test_multiplicacao(self):
        assert multiplicar(3, 7) == 21
        assert multiplicar(-2, 4) == -8
        assert multiplicar(0, 999) == 0

    def test_divisao(self):
        assert dividir(10, 2) == 5
        assert dividir(7, 3) == pytest.approx(2.3333, rel=1e-3)

    def test_divisao_por_zero(self):
        with pytest.raises(DivisaoPorZero):
            dividir(10, 0)

    def test_potencia(self):
        assert potencia(2, 10) == 1024
        assert potencia(5, 0) == 1
        assert potencia(9, 0.5) == pytest.approx(3.0)

    def test_raiz_quadrada(self):
        assert raiz_quadrada(144) == 12
        assert raiz_quadrada(2) == pytest.approx(math.sqrt(2))
        assert raiz_quadrada(0) == 0

    def test_raiz_negativa(self):
        with pytest.raises(ValorInvalido):
            raiz_quadrada(-4)

    def test_porcentagem(self):
        assert porcentagem(200, 15) == 30
        assert porcentagem(50, 50) == 25
        assert porcentagem(1000, 0) == 0


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Operações científicas
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestCientificas:
    def test_seno(self):
        assert seno(0) == pytest.approx(0)
        assert seno(90) == pytest.approx(1)
        assert seno(30) == pytest.approx(0.5)

    def test_cosseno(self):
        assert cosseno(0) == pytest.approx(1)
        assert cosseno(90) == pytest.approx(0, abs=1e-10)
        assert cosseno(60) == pytest.approx(0.5)

    def test_tangente(self):
        assert tangente(0) == pytest.approx(0)
        assert tangente(45) == pytest.approx(1)

    def test_tangente_indefinida(self):
        with pytest.raises(ValorInvalido):
            tangente(90)

    def test_logaritmo(self):
        assert logaritmo(100) == pytest.approx(2)
        assert logaritmo(1) == 0

    def test_logaritmo_invalido(self):
        with pytest.raises(ValorInvalido):
            logaritmo(0)
        with pytest.raises(ValorInvalido):
            logaritmo(-5)

    def test_ln(self):
        assert logaritmo_natural(math.e) == pytest.approx(1)
        assert logaritmo_natural(1) == 0

    def test_fatorial(self):
        assert fatorial(0) == 1
        assert fatorial(5) == 120
        assert fatorial(10) == 3628800

    def test_fatorial_invalido(self):
        with pytest.raises(ValorInvalido):
            fatorial(-1)
        with pytest.raises(ValorInvalido):
            fatorial(3.5)
        with pytest.raises(ValorInvalido):
            fatorial(171)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Utilitários
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestUtils:
    def test_formatar_inteiro(self):
        assert formatar_numero(42.0) == "42"
        assert formatar_numero(0.0) == "0"

    def test_formatar_decimal(self):
        assert formatar_numero(3.14159) == "3.14159"

    def test_registro(self):
        r = Registro(expressao="2 + 3", resultado=5.0)
        assert "2 + 3" in str(r)
        assert "5" in str(r)
