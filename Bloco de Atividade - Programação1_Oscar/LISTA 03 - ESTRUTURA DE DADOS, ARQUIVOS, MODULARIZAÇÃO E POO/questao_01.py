"""
Questão 1 - Ciclo atual, ciclo anterior e soma.

Percorre 10 ciclos (de 0 a 9) e, para cada um, exibe o ciclo atual, o ciclo
anterior e a soma dos dois. No primeiro ciclo, o anterior é considerado 0.
Conceitos: laço for com range(), expressão condicional e funções.
"""


def exibir_ciclos(total):
    """Imprime o ciclo atual, o anterior e a soma, para 'total' ciclos."""
    for ciclo in range(total):
        # No ciclo 0 não existe ciclo anterior, então usamos 0
        anterior = 0 if ciclo == 0 else ciclo - 1
        soma = ciclo + anterior
        print(f"Ciclo atual: {ciclo}, Ciclo anterior: {anterior}, Soma: {soma}")


def main():
    exibir_ciclos(10)


if __name__ == "__main__":
    main()
