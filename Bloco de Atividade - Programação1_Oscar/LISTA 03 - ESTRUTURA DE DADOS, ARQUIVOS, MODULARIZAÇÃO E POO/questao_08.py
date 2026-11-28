"""
Questão 8 - Tabuada.

Lê um número inteiro entre 1 e 10 e exibe a tabuada dele de 1 a 10.
Correção: o programa pedia um número entre 1 e 10, mas não validava; agora a
entrada é conferida.
"""


def ler_inteiro(mensagem, minimo=None, maximo=None):
    """Lê um número inteiro, repetindo até a entrada ser válida."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor deve ser maior ou igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"O valor deve ser menor ou igual a {maximo}.")
        else:
            return valor


def exibir_tabuada(numero):
    """Imprime a tabuada do número de 1 a 10."""
    print(f"Tabuada do {numero}")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")


def main():
    numero = ler_inteiro("Digite um número inteiro entre 1 e 10: ", minimo=1, maximo=10)
    exibir_tabuada(numero)


if __name__ == "__main__":
    main()
