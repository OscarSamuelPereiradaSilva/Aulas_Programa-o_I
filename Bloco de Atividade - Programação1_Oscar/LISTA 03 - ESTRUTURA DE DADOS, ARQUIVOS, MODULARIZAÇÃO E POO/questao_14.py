"""
Questão 14 - Fatorial.

Lê um número inteiro não negativo e calcula o fatorial dele.
Correção: o enunciado pede número não negativo, mas o programa aceitava
negativos (e devolvia 1, que é incorreto). Agora a entrada é validada.
Observação: 0! = 1 por definição.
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


def calcular_fatorial(numero):
    """Retorna o fatorial de 'numero' (n! = 1 x 2 x ... x n)."""
    fatorial = 1
    for i in range(1, numero + 1):
        fatorial *= i
    return fatorial


def main():
    numero = ler_inteiro("Digite um número inteiro não negativo: ", minimo=0)
    print(f"Fatorial de {numero}: {calcular_fatorial(numero)}")


if __name__ == "__main__":
    main()
