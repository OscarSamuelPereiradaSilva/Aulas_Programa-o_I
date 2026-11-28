"""
Questão 23 - Contagem de códigos de eventos.

Lê 10 códigos de eventos e exibe quantas vezes cada código apareceu.
Conceitos: lista, dicionário como contador e laço for.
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


def ler_codigos(quantidade):
    """Lê 'quantidade' códigos inteiros e retorna a lista."""
    codigos = []
    for i in range(quantidade):
        codigos.append(ler_inteiro(f"Digite o código do evento {i + 1}: "))
    return codigos


def contar_codigos(codigos):
    """Retorna um dicionário {codigo: quantidade de ocorrências}."""
    contagem = {}
    for codigo in codigos:
        if codigo in contagem:
            contagem[codigo] += 1
        else:
            contagem[codigo] = 1
    return contagem


def main():
    codigos = ler_codigos(10)
    contagem = contar_codigos(codigos)

    for codigo, quantidade in contagem.items():
        print(f"Código {codigo}: {quantidade} vez(es)")


if __name__ == "__main__":
    main()
