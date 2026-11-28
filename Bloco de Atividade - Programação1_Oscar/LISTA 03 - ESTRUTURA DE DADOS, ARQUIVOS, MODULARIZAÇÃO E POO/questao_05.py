"""
Questão 5 - Contagem regressiva de portas.

Exibe os números de 200 até 0, de 5 em 5, em ordem decrescente.
Conceitos: laço for com range(início, fim, passo) e passo negativo.
"""


def exibir_portas(inicio, passo):
    """Imprime de 'inicio' até 0 (inclusive), diminuindo 'passo' a cada volta."""
    # O fim é -1 porque o range não inclui o valor final; assim o 0 é impresso
    for porta in range(inicio, -1, -passo):
        print(porta)


def main():
    exibir_portas(200, 5)


if __name__ == "__main__":
    main()
