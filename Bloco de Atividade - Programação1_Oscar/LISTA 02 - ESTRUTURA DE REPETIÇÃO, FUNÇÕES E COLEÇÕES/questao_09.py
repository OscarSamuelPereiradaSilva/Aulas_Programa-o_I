"""
Questão 9 - Estatísticas de notas.

Lê 5 notas (repetindo em caso de entrada inválida) e exibe a lista,
a média, a maior e a menor nota.
Conceitos: while, try/except (ValueError), sum(), max() e min().
"""


def ler_notas(quantidade):
    """Lê 'quantidade' notas válidas (entre 0 e 10) e retorna a lista."""
    notas = []
    while len(notas) < quantidade:
        try:
            nota = float(input("Digite a nota: "))
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue
        if 0 <= nota <= 10:
            notas.append(nota)
        else:
            print("A nota deve estar entre 0 e 10.")
    return notas


def main():
    notas = ler_notas(5)

    print(f"Notas: {notas}")
    print(f"Média: {sum(notas) / len(notas):.2f}")
    print(f"Maior nota: {max(notas)}")
    print(f"Menor nota: {min(notas)}")


if __name__ == "__main__":
    main()
