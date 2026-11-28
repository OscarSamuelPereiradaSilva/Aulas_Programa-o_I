"""
Questão 27 - Agenda de contatos com arquivo de texto.

Cadastra pessoas (nome, endereço, DD e telefone) em uma lista de dicionários,
exibe todas, grava a agenda no arquivo agenda.txt e permite pesquisar um
contato pelo nome.
Melhoria: a pesquisa não diferencia maiúsculas de minúsculas e a resposta
"sim/não" é validada.
"""

ARQUIVO = "agenda.txt"


def ler_texto(mensagem):
    """Lê um texto não vazio, repetindo até a entrada ser válida."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("O campo não pode ficar vazio.")


def perguntar_sim_nao(mensagem):
    """Pergunta sim/não; retorna True para 'sim' e False para 'não'."""
    while True:
        resposta = input(mensagem).strip().lower()
        if resposta in ("sim", "s"):
            return True
        if resposta in ("não", "nao", "n"):
            return False
        print("Resposta inválida. Digite sim ou não.")


def cadastrar_pessoa():
    """Lê os dados de uma pessoa e retorna um dicionário."""
    return {
        "nome": ler_texto("Digite o nome: "),
        "endereco": ler_texto("Digite o endereço: "),
        "dd": ler_texto("Digite o DD: "),
        "telefone": ler_texto("Digite o telefone: "),
    }


def exibir_contatos(pessoas):
    """Imprime todos os contatos na tela."""
    print("Contatos cadastrados:")
    for pessoa in pessoas:
        print(f"Nome: {pessoa['nome']}")
        print(f"Endereço: {pessoa['endereco']}")
        print(f"DD: {pessoa['dd']}")
        print(f"Telefone: {pessoa['telefone']}")
        print("-" * 25)


def salvar_agenda(pessoas):
    """Grava os contatos no arquivo de texto, separados por uma linha."""
    with open(ARQUIVO, "w") as arquivo:
        for pessoa in pessoas:
            arquivo.write("-" * 25 + "\n")
            arquivo.write(f"Nome: {pessoa['nome']}\n")
            arquivo.write(f"Endereço: {pessoa['endereco']}\n")
            arquivo.write(f"DD: {pessoa['dd']}\n")
            arquivo.write(f"Telefone: {pessoa['telefone']}\n")
        arquivo.write("-" * 25 + "\n")


def buscar_pessoa(pessoas, nome):
    """Retorna a primeira pessoa com o nome informado ou None se não existir."""
    for pessoa in pessoas:
        if pessoa["nome"].lower() == nome.lower():
            return pessoa
    return None


def main():
    pessoas = []

    continuar = True
    while continuar:
        pessoas.append(cadastrar_pessoa())
        continuar = perguntar_sim_nao("Deseja cadastrar uma nova pessoa? (sim/não): ")

    exibir_contatos(pessoas)
    salvar_agenda(pessoas)

    nome_busca = ler_texto("Digite o nome para pesquisa: ")
    pessoa = buscar_pessoa(pessoas, nome_busca)

    if pessoa is not None:
        print(f"DD: {pessoa['dd']}")
        print(f"Telefone: {pessoa['telefone']}")
    else:
        print("Contato não encontrado")


if __name__ == "__main__":
    main()
