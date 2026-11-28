"""
Questão 30 (parte 1) - Módulo de funções matemáticas.

Este arquivo é um módulo: reúne as operações da calculadora para serem
importadas por outro programa (veja calculadora.py).
Local: pasta funcoes/ (pacote), arquivo calc.py.
Observação: as funções não tratam divisão por zero; essa verificação é feita
no programa que as utiliza (calculadora.py).
"""


def somar(a, b):
    """Retorna a soma de a e b."""
    return a + b


def subtrair(a, b):
    """Retorna a diferença entre a e b (a - b)."""
    return a - b


def multiplicar(a, b):
    """Retorna o produto de a e b."""
    return a * b


def dividir(a, b):
    """Retorna a divisão de a por b (b deve ser diferente de zero)."""
    return a / b


def divisao_inteira(a, b):
    """Retorna a parte inteira da divisão de a por b (b deve ser diferente de zero)."""
    return a // b


def resto_divisao(a, b):
    """Retorna o resto da divisão de a por b (b deve ser diferente de zero)."""
    return a % b
