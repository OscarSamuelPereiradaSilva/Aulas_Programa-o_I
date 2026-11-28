"""
Questão 33 - Pokédex (Programação Orientada a Objetos).

Sistema de cadastro de Pokémon com uma classe Pokemon e um menu com as
operações: cadastrar, consultar, atualizar, excluir e listar.
Conceitos: classe, atributos, métodos, objeto, lista de objetos e funções.
Correções: entradas numéricas validadas, número da Pokédex único (não permite
cadastrar dois Pokémon com o mesmo número) e campos de texto obrigatórios.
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


def ler_texto(mensagem):
    """Lê um texto não vazio, repetindo até a entrada ser válida."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("O campo não pode ficar vazio.")


class Pokemon:
    """Representa um Pokémon da Pokédex."""

    def __init__(self, numero, nome, tipo, nivel, hp):
        """Construtor: guarda os dados do Pokémon nos atributos do objeto."""
        self.numero = numero
        self.nome = nome
        self.tipo = tipo
        self.nivel = nivel
        self.hp = hp

    def exibir_informacoes(self):
        """Exibe as informações do Pokémon na tela."""
        print(f"Número: {self.numero}")
        print(f"Nome: {self.nome}")
        print(f"Tipo: {self.tipo}")
        print(f"Nível: {self.nivel}")
        print(f"HP: {self.hp}")

    def atualizar_dados(self, nome, tipo, nivel, hp):
        """Atualiza o nome, tipo, nível e HP do Pokémon."""
        self.nome = nome
        self.tipo = tipo
        self.nivel = nivel
        self.hp = hp

    def subir_nivel(self):
        """Aumenta o nível do Pokémon em 1 (método disponível para uso futuro)."""
        self.nivel += 1


def buscar_pokemon(pokedex, numero):
    """Retorna o Pokémon com o número informado ou None se não existir."""
    for pokemon in pokedex:
        if pokemon.numero == numero:
            return pokemon
    return None


def exibir_menu():
    """Imprime as opções do menu."""
    print("========= POKÉDEX =========")
    print("0 - Sair")
    print("1 - Cadastrar Pokémon")
    print("2 - Consultar Pokémon")
    print("3 - Atualizar Pokémon")
    print("4 - Excluir Pokémon")
    print("5 - Listar Pokémon")
    print("============================")


def cadastrar_pokemon(pokedex):
    """Cadastra um novo Pokémon, se o número ainda não estiver em uso."""
    numero = ler_inteiro("Digite o número da Pokédex: ", minimo=1)
    if buscar_pokemon(pokedex, numero) is not None:
        print("Já existe um Pokémon com esse número.")
        return

    nome = ler_texto("Digite o nome: ")
    tipo = ler_texto("Digite o tipo: ")
    nivel = ler_inteiro("Digite o nível: ", minimo=1, maximo=100)
    hp = ler_inteiro("Digite os pontos de vida (HP): ", minimo=1)

    pokedex.append(Pokemon(numero, nome, tipo, nivel, hp))
    print("Pokémon cadastrado com sucesso.")


def consultar_pokemon(pokedex):
    """Consulta e exibe um Pokémon pelo número."""
    numero = ler_inteiro("Digite o número da Pokédex para consulta: ", minimo=1)
    pokemon = buscar_pokemon(pokedex, numero)

    if pokemon is not None:
        pokemon.exibir_informacoes()
    else:
        print("Pokémon não encontrado.")


def atualizar_pokemon(pokedex):
    """Atualiza os dados de um Pokémon pelo número."""
    numero = ler_inteiro("Digite o número da Pokédex para atualizar: ", minimo=1)
    pokemon = buscar_pokemon(pokedex, numero)

    if pokemon is None:
        print("Pokémon não encontrado.")
        return

    nome = ler_texto("Digite o novo nome: ")
    tipo = ler_texto("Digite o novo tipo: ")
    nivel = ler_inteiro("Digite o novo nível: ", minimo=1, maximo=100)
    hp = ler_inteiro("Digite o novo HP: ", minimo=1)
    pokemon.atualizar_dados(nome, tipo, nivel, hp)
    print("Pokémon atualizado com sucesso.")


def excluir_pokemon(pokedex):
    """Exclui um Pokémon pelo número."""
    numero = ler_inteiro("Digite o número da Pokédex para excluir: ", minimo=1)
    pokemon = buscar_pokemon(pokedex, numero)

    if pokemon is not None:
        pokedex.remove(pokemon)
        print("Pokémon excluído com sucesso.")
    else:
        print("Pokémon não encontrado.")


def listar_pokemons(pokedex):
    """Lista todos os Pokémon cadastrados."""
    if not pokedex:
        print("Nenhum Pokémon cadastrado.")
        return

    for pokemon in pokedex:
        pokemon.exibir_informacoes()
        print("-" * 20)


def main():
    pokedex = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_pokemon(pokedex)
        elif opcao == "2":
            consultar_pokemon(pokedex)
        elif opcao == "3":
            atualizar_pokemon(pokedex)
        elif opcao == "4":
            excluir_pokemon(pokedex)
        elif opcao == "5":
            listar_pokemons(pokedex)
        elif opcao == "0":
            print("Encerrando a Pokédex...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
