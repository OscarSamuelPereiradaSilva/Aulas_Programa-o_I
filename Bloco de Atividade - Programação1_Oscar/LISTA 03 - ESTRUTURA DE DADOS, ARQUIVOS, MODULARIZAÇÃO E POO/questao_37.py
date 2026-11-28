"""
Questão 37 - CRUD de Pokémons com classe e arquivo JSON.

Sistema com menu para cadastrar, listar, atualizar, excluir e exibir o Pokémon
de maior nível. Os dados ficam salvos em pokemons.json (carregados ao abrir e
salvos a cada alteração).
Conceitos: classe, objetos, JSON (json.load / json.dump), try/except e funções.
Correções: se o arquivo JSON estiver vazio ou corrompido, o programa começa com
a lista vazia em vez de quebrar; o nível é validado e a busca ignora maiúsculas.
"""

import json

ARQUIVO = "pokemons.json"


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


def ler_texto(mensagem):
    """Lê um texto não vazio, repetindo até a entrada ser válida."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("O campo não pode ficar vazio.")


class Pokemon:
    """Representa um Pokémon com nome e nível."""

    def __init__(self, nome, nivel):
        self.nome = nome
        self.nivel = nivel

    def to_dict(self):
        """Converte o Pokémon em um dicionário (formato que o JSON consegue salvar)."""
        return {"nome": self.nome, "nivel": self.nivel}


def carregar_dados():
    """Carrega os Pokémons do arquivo JSON e retorna a lista de objetos."""
    pokemons = []
    try:
        with open(ARQUIVO, "r") as arquivo:
            dados = json.load(arquivo)
            for item in dados:
                pokemons.append(Pokemon(item["nome"], item["nivel"]))
    except FileNotFoundError:
        # Primeira execução: o arquivo ainda não existe
        pass
    except (json.JSONDecodeError, KeyError, TypeError):
        print("Arquivo de dados inválido. Iniciando com a lista vazia.")
        pokemons = []
    return pokemons


def salvar_dados(pokemons):
    """Salva os Pokémons no arquivo JSON."""
    lista_dados = []
    for pokemon in pokemons:
        lista_dados.append(pokemon.to_dict())

    with open(ARQUIVO, "w") as arquivo:
        json.dump(lista_dados, arquivo, ensure_ascii=False, indent=4)


def buscar_pokemon(pokemons, nome):
    """Retorna o Pokémon com o nome informado ou None se não existir."""
    for pokemon in pokemons:
        if pokemon.nome.lower() == nome.lower():
            return pokemon
    return None


def cadastrar_pokemon(pokemons):
    """Cadastra um novo Pokémon."""
    nome = ler_texto("Digite o nome do Pokémon: ")
    nivel = ler_inteiro("Digite o nível do Pokémon: ", minimo=1, maximo=100)
    pokemons.append(Pokemon(nome, nivel))
    print("Pokémon cadastrado com sucesso.")


def listar_pokemons(pokemons):
    """Lista todos os Pokémons cadastrados."""
    if not pokemons:
        print("Nenhum Pokémon cadastrado.")
        return
    for pokemon in pokemons:
        print(f"{pokemon.nome} - Nível {pokemon.nivel}")


def atualizar_pokemon(pokemons):
    """Atualiza o nome e o nível de um Pokémon, localizado pelo nome atual."""
    nome_busca = ler_texto("Digite o nome do Pokémon que deseja atualizar: ")
    pokemon = buscar_pokemon(pokemons, nome_busca)

    if pokemon is None:
        print("Pokémon não encontrado.")
        return

    pokemon.nome = ler_texto("Digite o novo nome: ")
    pokemon.nivel = ler_inteiro("Digite o novo nível: ", minimo=1, maximo=100)
    print("Pokémon atualizado com sucesso.")


def excluir_pokemon(pokemons):
    """Exclui um Pokémon cadastrado, localizado pelo nome."""
    nome_busca = ler_texto("Digite o nome do Pokémon que deseja excluir: ")
    pokemon = buscar_pokemon(pokemons, nome_busca)

    if pokemon is None:
        print("Pokémon não encontrado.")
        return

    pokemons.remove(pokemon)
    print("Pokémon excluído com sucesso.")


def exibir_maior_nivel(pokemons):
    """Identifica e exibe o Pokémon que possui o maior nível."""
    if not pokemons:
        print("Nenhum Pokémon cadastrado.")
        return

    maior = pokemons[0]
    for pokemon in pokemons:
        if pokemon.nivel > maior.nivel:
            maior = pokemon
    print(f"Pokémon de maior nível: {maior.nome} (Nível {maior.nivel})")


def exibir_menu():
    """Imprime as opções do menu."""
    print("========= MENU POKÉMON =========")
    print("1 - Cadastrar Pokémon")
    print("2 - Listar Pokémons")
    print("3 - Atualizar Pokémon")
    print("4 - Excluir Pokémon")
    print("5 - Exibir Pokémon de maior nível")
    print("0 - Sair")


def main():
    pokemons = carregar_dados()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_pokemon(pokemons)
            salvar_dados(pokemons)  # salva após cada alteração
        elif opcao == "2":
            listar_pokemons(pokemons)
        elif opcao == "3":
            atualizar_pokemon(pokemons)
            salvar_dados(pokemons)
        elif opcao == "4":
            excluir_pokemon(pokemons)
            salvar_dados(pokemons)
        elif opcao == "5":
            exibir_maior_nivel(pokemons)
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
