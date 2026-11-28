"""
Questão 24 - Lista de convidados para um jantar.

Simula a manipulação de uma lista: substituir, inserir no início, no meio e no
fim, remover do fim e, por fim, limpar a lista.
Conceitos: index(), insert(), append(), pop(), clear() e len().
"""


def convidar(convidados):
    """Imprime o convite para cada pessoa da lista."""
    for pessoa in convidados:
        print(f"Você está convidado(a) para o jantar, {pessoa}!")


def main():
    convidados = ["Ana", "Bruno", "Carla", "Diego", "Elisa"]

    convidar(convidados)

    # Substitui Bruno por Fernanda, usando o índice de Bruno
    indice = convidados.index("Bruno")
    convidados[indice] = "Fernanda"
    convidar(convidados)

    # Novos convidados: início, meio e fim da lista
    convidados.insert(0, "Gustavo")
    convidados.insert(len(convidados) // 2, "Helena")  # len() dá o tamanho atual
    convidados.append("Igor")
    print(f"Lista atualizada: {convidados}")

    # Mantém apenas 2 convidados, removendo sempre o último
    while len(convidados) > 2:
        removido = convidados.pop()
        print(f"Infelizmente, {removido} não poderá participar.")

    for pessoa in convidados:
        print(f"Convite confirmado para {pessoa}.")

    # Esvazia a lista
    convidados.clear()
    print(f"Lista final: {convidados}")


if __name__ == "__main__":
    main()
