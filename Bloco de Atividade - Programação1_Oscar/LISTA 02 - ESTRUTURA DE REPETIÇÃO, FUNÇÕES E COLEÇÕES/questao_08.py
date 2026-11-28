"""
Questão 8 - Quantidade de estudantes aprovados.

Lê a nota de 10 estudantes e conta quantos têm nota maior ou igual a 7,0.
Conceitos: lista, laço for, contador e condicional.
"""


def ler_nota(mensagem):
    """Lê uma nota entre 0 e 10, repetindo até a entrada ser válida."""
    while True:
        try:
            nota = float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue
        if 0 <= nota <= 10:
            return nota
        print("A nota deve estar entre 0 e 10.")


def contar_aprovados(notas, nota_minima=7.0):
    """Retorna quantas notas são maiores ou iguais à nota mínima."""
    aprovados = 0
    for nota in notas:
        if nota >= nota_minima:
            aprovados += 1
    return aprovados


def main():
    notas = []
    for i in range(10):
        notas.append(ler_nota(f"Digite a nota do estudante {i + 1}: "))

    print(f"Quantidade de estudantes aprovados: {contar_aprovados(notas)}")


if __name__ == "__main__":
    main()
