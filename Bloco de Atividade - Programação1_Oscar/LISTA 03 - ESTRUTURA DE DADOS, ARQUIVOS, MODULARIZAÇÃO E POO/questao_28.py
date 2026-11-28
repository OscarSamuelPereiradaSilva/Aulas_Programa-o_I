"""
Questão 28 - Pesquisa de pessoas por DD.

Usa uma lista de pessoas já cadastradas, lê um DD e exibe quantas pessoas
têm esse DD e quais são.
Conceitos: lista de dicionários, filtro por condição e funções.
"""

PESSOAS = [
    {"nome": "Coragem o Cão Covarde", "endereco": "Lugar Nenhum, 120", "dd": "77", "telefone": "99999-1234"},
    {"nome": "Bob Esponja", "endereco": "Fenda do Biquíni, 124", "dd": "13", "telefone": "98888-5678"},
    {"nome": "Homer Simpson", "endereco": "Avenida Evergreen Terrace, 742", "dd": "11", "telefone": "97777-4321"},
    {"nome": "Ash Ketchum", "endereco": "Cidade de Pallet, 25", "dd": "21", "telefone": "96666-1515"},
]


def ler_dd(mensagem):
    """Lê um DD com 2 dígitos numéricos, repetindo até ser válido."""
    while True:
        dd = input(mensagem).strip()
        if len(dd) == 2 and dd.isdigit():
            return dd
        print("DD inválido. Digite 2 números (ex.: 77).")


def buscar_por_dd(pessoas, dd):
    """Retorna a lista de nomes das pessoas que possuem o DD informado."""
    nomes = []
    for pessoa in pessoas:
        if pessoa["dd"] == dd:
            nomes.append(pessoa["nome"])
    return nomes


def main():
    dd_pesquisa = ler_dd("Digite o DD para pesquisa: ")
    nomes = buscar_por_dd(PESSOAS, dd_pesquisa)

    print(f"Quantidade de pessoas cadastradas no DD {dd_pesquisa}: {len(nomes)}")
    if nomes:
        print("Nomes encontrados:")
        for nome in nomes:
            print(f"- {nome}")


if __name__ == "__main__":
    main()
