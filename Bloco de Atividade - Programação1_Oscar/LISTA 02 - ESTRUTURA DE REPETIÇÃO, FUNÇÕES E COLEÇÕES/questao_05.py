"""
Questão 5 - Contagem regressiva.

Exibe os números de 10 até 1 em ordem decrescente.
Conceitos: laço for com range() e passo negativo.
"""


def contagem_regressiva(inicio):
    """Imprime os números de 'inicio' até 1, em ordem decrescente."""
    # range(inicio, 0, -1): começa em 'inicio', para antes do 0, passo -1
    for numero in range(inicio, 0, -1):
        print(numero)


def main():
    contagem_regressiva(10)


if __name__ == "__main__":
    main()
