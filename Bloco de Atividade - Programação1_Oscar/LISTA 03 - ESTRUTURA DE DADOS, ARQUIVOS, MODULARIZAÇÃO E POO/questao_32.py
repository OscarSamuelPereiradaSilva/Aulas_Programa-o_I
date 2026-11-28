"""
Questão 32 - Cavaleiros convocados (manipulação de lista).

Parte de uma lista de cavaleiros e: adiciona um no final, insere outro no
início, remove um pelo nome, remove o último, exibe o primeiro, ordena a lista
e mostra as quantidades.
Conceitos: append(), insert(), remove(), pop(), sort() e len().
"""


def main():
    cavaleiros = ["Aiolia", "Shaka", "Mu", "Milo", "Camus"]
    print(f"Quantidade inicial de Cavaleiros convocados: {len(cavaleiros)}")

    cavaleiros.append("Aiolos")      # adiciona no final
    cavaleiros.insert(0, "Dohko")    # insere no início (índice 0)
    cavaleiros.remove("Milo")        # remove pelo nome

    ultimo_removido = cavaleiros.pop()  # remove e devolve o último ("Aiolos")
    print(f"Cavaleiro removido: {ultimo_removido}")

    print(f"Cavaleiro na primeira posição: {cavaleiros[0]}")

    cavaleiros.sort()  # ordena em ordem alfabética

    print("Cavaleiros que participarão da batalha:")
    for cavaleiro in cavaleiros:
        print(cavaleiro)

    print(f"Quantidade de Cavaleiros restantes: {len(cavaleiros)}")


if __name__ == "__main__":
    main()
