"""
Calculadora Python — Módulo de operações matemáticas.

Contém operações básicas, científicas, exceções customizadas e modelos de dados.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import datetime


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Exceções customizadas
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class CalculadoraErro(Exception):
    """Erro base da calculadora."""


class DivisaoPorZero(CalculadoraErro):
    """Divisão por zero."""

    def __init__(self) -> None:
        super().__init__("Divisão por zero não é permitida.")


class ValorInvalido(CalculadoraErro):
    """Valor de entrada inválido para a operação."""

    def __init__(self, msg: str = "Valor inválido para esta operação.") -> None:
        super().__init__(msg)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Modelo de dados — Histórico
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

@dataclass
class Registro:
    """Uma entrada no histórico de operações."""

    expressao: str
    resultado: float
    timestamp: str = field(
        default_factory=lambda: datetime.now().strftime("%H:%M:%S")
    )

    def __str__(self) -> str:
        return f"[{self.timestamp}]  {self.expressao} = {formatar_numero(self.resultado)}"


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Utilitários
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def formatar_numero(n: float) -> str:
    """Formata número removendo zeros desnecessários."""
    if n == int(n) and abs(n) < 1e15:
        return str(int(n))
    return f"{n:.10g}"


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Operações básicas
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def somar(a: float, b: float) -> float:
    """Retorna a + b."""
    return a + b


def subtrair(a: float, b: float) -> float:
    """Retorna a - b."""
    return a - b


def multiplicar(a: float, b: float) -> float:
    """Retorna a × b."""
    return a * b


def dividir(a: float, b: float) -> float:
    """Retorna a ÷ b. Levanta DivisaoPorZero se b == 0."""
    if b == 0:
        raise DivisaoPorZero()
    return a / b


def potencia(a: float, b: float) -> float:
    """Retorna a elevado a b."""
    return a ** b


def raiz_quadrada(n: float) -> float:
    """Retorna √n. Levanta ValorInvalido se n < 0."""
    if n < 0:
        raise ValorInvalido("Raiz quadrada de número negativo.")
    return math.sqrt(n)


def porcentagem(valor: float, pct: float) -> float:
    """Retorna pct% de valor."""
    return valor * (pct / 100)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Operações científicas
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def seno(angulo_graus: float) -> float:
    """Retorna sin(ângulo) — entrada em graus."""
    return math.sin(math.radians(angulo_graus))


def cosseno(angulo_graus: float) -> float:
    """Retorna cos(ângulo) — entrada em graus."""
    return math.cos(math.radians(angulo_graus))


def tangente(angulo_graus: float) -> float:
    """Retorna tan(ângulo) — entrada em graus."""
    rad = math.radians(angulo_graus)
    if math.isclose(math.cos(rad), 0, abs_tol=1e-10):
        raise ValorInvalido(f"Tangente indefinida para {angulo_graus}°.")
    return math.tan(rad)


def logaritmo(n: float) -> float:
    """Retorna log₁₀(n)."""
    if n <= 0:
        raise ValorInvalido("Logaritmo aceita apenas valores positivos.")
    return math.log10(n)


def logaritmo_natural(n: float) -> float:
    """Retorna ln(n)."""
    if n <= 0:
        raise ValorInvalido("Logaritmo natural aceita apenas valores positivos.")
    return math.log(n)


def fatorial(n: float) -> float:
    """Retorna n! (n deve ser inteiro não-negativo ≤ 170)."""
    if n < 0 or n != int(n):
        raise ValorInvalido("Fatorial aceita apenas inteiros não-negativos.")
    if n > 170:
        raise ValorInvalido("Fatorial suporta até 170.")
    return float(math.factorial(int(n)))


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Constantes
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PI = math.pi
EULER = math.e

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#  Mapeamentos (para uso pela CLI)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

OPERACOES_BASICAS = {
    "1": ("Soma", "+", somar),
    "2": ("Subtração", "−", subtrair),
    "3": ("Multiplicação", "×", multiplicar),
    "4": ("Divisão", "÷", dividir),
    "5": ("Potência", "^", potencia),
    "6": ("Raiz Quadrada", "√", raiz_quadrada),
    "7": ("Porcentagem", "%", porcentagem),
}

OPERACOES_CIENTIFICAS = {
    "1": ("Seno", "sin", seno),
    "2": ("Cosseno", "cos", cosseno),
    "3": ("Tangente", "tan", tangente),
    "4": ("Logaritmo (base 10)", "log", logaritmo),
    "5": ("Logaritmo Natural", "ln", logaritmo_natural),
    "6": ("Fatorial", "!", fatorial),
}
