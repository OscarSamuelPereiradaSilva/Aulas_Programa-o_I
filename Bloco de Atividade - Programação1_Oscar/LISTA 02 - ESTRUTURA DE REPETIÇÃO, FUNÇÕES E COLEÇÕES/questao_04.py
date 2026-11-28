"""
Questão 4 - Soma dos números ímpares de 1 a 10.

Conceitos: laço for com range(), operador módulo (%) e acumulador.
"""


def somar_impares(inicio, fim):
    """Retorna a soma dos números ímpares de 'inicio' até 'fim' (inclusive)."""
    soma = 0
    for numero in range(inicio, fim + 1):
        if numero % 2 != 0:  # número ímpar tem resto 1 na divisão por 2
            soma += numero
    return soma


def main():
    soma = somar_impares(1, 10)
    print(f"Soma dos números ímpares: {soma}")


if __name__ == "__main__":
    main()
