"""
Questão 6 - Tabuada.

Lê um número inteiro e exibe a tabuada de 1 a 10.
Conceitos: laço for, f-strings e funções.
"""


def ler_inteiro(mensagem):
    """Lê um número inteiro do usuário, repetindo até a entrada ser válida."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def exibir_tabuada(numero):
    """Imprime a tabuada do número de 1 a 10."""
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")


def main():
    numero = ler_inteiro("Digite um número inteiro: ")
    exibir_tabuada(numero)


if __name__ == "__main__":
    main()
