"""
Questão 7 - Triângulo de números.

Lê um número inteiro N e exibe N linhas: na linha 1, o número 1 uma vez; na
linha 2, o número 2 duas vezes; e assim por diante.
Exemplo para N = 3:
1
2 2
3 3 3
Conceitos: laço for, repetição de strings e strip().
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


def exibir_triangulo(numero):
    """Imprime o triângulo de números com 'numero' linhas."""
    for linha in range(1, numero + 1):
        # "linha " repetido 'linha' vezes; strip() remove o espaço sobrando no fim
        print((f"{linha} " * linha).strip())


def main():
    numero = ler_inteiro("Digite um número inteiro: ", minimo=1)
    exibir_triangulo(numero)


if __name__ == "__main__":
    main()
