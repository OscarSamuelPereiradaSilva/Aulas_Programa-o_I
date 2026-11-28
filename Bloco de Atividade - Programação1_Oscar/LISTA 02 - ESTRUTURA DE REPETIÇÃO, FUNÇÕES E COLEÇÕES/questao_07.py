"""
Questão 7 - Média de notas.

Lê uma quantidade de notas informada pelo usuário e calcula a média.
Conceitos: lista, laço for, tratamento de exceção (try/except) e funções.
"""


def ler_inteiro(mensagem, minimo=None):
    """Lê um inteiro do usuário, repetindo até a entrada ser válida."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor deve ser maior ou igual a {minimo}.")
            continue
        return valor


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


def calcular_media(notas):
    """Retorna a média da lista. Gera ZeroDivisionError se a lista for vazia."""
    return sum(notas) / len(notas)


def main():
    notas = []
    quantidade = ler_inteiro("Quantas notas deseja informar? ", minimo=0)

    for _ in range(quantidade):
        notas.append(ler_nota("Digite a nota: "))

    try:
        media = calcular_media(notas)
        print(f"Média das notas: {media:.2f}")
    except ZeroDivisionError:
        # ocorre quando o usuário informa 0 notas
        print("Não é possível calcular a média: a lista de notas está vazia.")


if __name__ == "__main__":
    main()
