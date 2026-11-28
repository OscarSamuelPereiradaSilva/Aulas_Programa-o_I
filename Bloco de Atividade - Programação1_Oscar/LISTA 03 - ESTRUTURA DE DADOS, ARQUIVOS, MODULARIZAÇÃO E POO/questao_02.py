"""
Questão 2 - Produto ou soma de dois valores.

Lê dois valores inteiros. Se o produto for menor ou igual a 1000, o resultado
é o próprio produto; caso contrário, o resultado é a soma dos dois valores.
Conceitos: if/else e funções.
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


def calcular_resultado(valor1, valor2):
    """Retorna o produto se for <= 1000; caso contrário, retorna a soma."""
    produto = valor1 * valor2
    if produto <= 1000:
        return produto
    return valor1 + valor2


def main():
    valor1 = ler_inteiro("Digite o primeiro valor: ")
    valor2 = ler_inteiro("Digite o segundo valor: ")
    print(f"Resultado: {calcular_resultado(valor1, valor2)}")


if __name__ == "__main__":
    main()
