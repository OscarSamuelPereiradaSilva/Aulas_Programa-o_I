"""
Questão 17 - Agenda de contatos.

Cadastra 3 contatos (nome e telefone) em um dicionário e busca um contato
pelo nome.
Conceitos: dicionário, operador 'in' e funções.
"""


def cadastrar_contatos(quantidade):
    """Retorna um dicionário {nome: telefone} com 'quantidade' contatos."""
    agenda = {}
    for _ in range(quantidade):
        nome = input("Digite o nome do contato: ")
        telefone = input("Digite o telefone do contato: ")
        agenda[nome] = telefone
    return agenda


def buscar_contato(agenda, nome):
    """Retorna o telefone do contato ou None se ele não existir."""
    return agenda.get(nome)


def main():
    agenda = cadastrar_contatos(3)
    nome_busca = input("Digite o nome que deseja buscar: ")

    telefone = buscar_contato(agenda, nome_busca)
    if telefone is not None:
        print(f"Telefone: {telefone}")
    else:
        print("Contato não encontrado.")


if __name__ == "__main__":
    main()
