"""
Questão 9 - Média de identificadores em um intervalo.

Lê o primeiro e o último identificador e calcula a média de todos os números
inteiros entre eles (inclusive).
Correção: se o último fosse menor que o primeiro, o contador ficava em zero e
ocorria divisão por zero. Agora o último identificador não pode ser menor que
o primeiro.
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


def calcular_media_intervalo(primeiro, ultimo):
    """Retorna a média dos inteiros de 'primeiro' até 'ultimo' (inclusive)."""
    soma = 0
    contador = 0

    for identificador in range(primeiro, ultimo + 1):
        soma += identificador
        contador += 1

    return soma / contador


def main():
    primeiro = ler_inteiro("Digite o primeiro identificador: ")
    ultimo = ler_inteiro("Digite o último identificador: ", minimo=primeiro)

    media = calcular_media_intervalo(primeiro, ultimo)
    print(f"Média dos identificadores: {media:.2f}")


if __name__ == "__main__":
    main()
