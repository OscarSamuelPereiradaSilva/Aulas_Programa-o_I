"""
Questão 14 - Contagem de palavras.

Lê uma frase e conta quantas vezes cada palavra aparece.
Conceitos: split(), dicionário como contador e laço for.
"""


def contar_palavras(frase):
    """Retorna um dicionário {palavra: quantidade de ocorrências}."""
    palavras = frase.split()  # separa a frase pelos espaços
    contagem = {}

    for palavra in palavras:
        if palavra in contagem:
            contagem[palavra] += 1
        else:
            contagem[palavra] = 1

    return contagem


def main():
    frase = input("Digite uma frase: ")
    contagem = contar_palavras(frase)

    for palavra, quantidade in contagem.items():
        print(f"{palavra}: {quantidade}")


if __name__ == "__main__":
    main()
