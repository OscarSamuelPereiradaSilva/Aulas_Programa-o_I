"""
Questão 16 - Múltiplos de 7 em um intervalo.

Lê os limites de um intervalo e conta quantos números dentro dele (inclusive)
são múltiplos de 7. A ordem em que os limites são digitados não importa.
Conceitos: min(), max(), operador módulo (%) e contador.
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


def contar_multiplos_de_7(inicio, fim):
    """Conta os múltiplos de 7 no intervalo, com os dois limites inclusos."""
    contador = 0
    for numero in range(min(inicio, fim), max(inicio, fim) + 1):
        if numero % 7 == 0:
            contador += 1
    return contador


def main():
    inicio = ler_inteiro("Digite o limite inicial do intervalo: ")
    fim = ler_inteiro("Digite o limite final do intervalo: ")

    print(f"Quantidade de códigos múltiplos de 7: {contar_multiplos_de_7(inicio, fim)}")


if __name__ == "__main__":
    main()
