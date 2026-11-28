"""
Questão 3 - Percorrendo uma lista.

Exibe, uma por linha, as linguagens de programação de uma lista.
Conceitos: lista e laço for.
"""


def exibir_linguagens(linguagens):
    """Imprime cada elemento da lista em uma linha."""
    for linguagem in linguagens:
        print(linguagem)


def main():
    linguagens = ["Python", "Java", "C++", "JavaScript", "C#"]
    exibir_linguagens(linguagens)


if __name__ == "__main__":
    main()
