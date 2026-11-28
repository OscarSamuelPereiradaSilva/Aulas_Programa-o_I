"""
Questão 35 - CRUD de equipamentos (funções e menu).

Sistema com menu para cadastrar, listar, atualizar, excluir e exibir o
equipamento de maior custo de reparo. CRUD = Create, Read, Update, Delete
(criar, ler, atualizar e excluir).
Melhorias: a lista é passada como parâmetro (em vez de variável global), a
busca por nome não diferencia maiúsculas de minúsculas e as entradas são
validadas.
"""


def ler_texto(mensagem):
    """Lê um texto não vazio, repetindo até a entrada ser válida."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("O campo não pode ficar vazio.")


def ler_decimal(mensagem, minimo=None, maximo=None):
    """Lê um número decimal, repetindo até a entrada ser válida."""
    while True:
        try:
            valor = float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor deve ser maior ou igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"O valor deve ser menor ou igual a {maximo}.")
        else:
            return valor


def buscar_equipamento(equipamentos, nome):
    """Retorna o equipamento com o nome informado ou None se não existir."""
    for equipamento in equipamentos:
        if equipamento["nome"].lower() == nome.lower():
            return equipamento
    return None


def cadastrar_equipamento(equipamentos):
    """Cadastra um novo equipamento e seu custo estimado de reparo."""
    nome = ler_texto("Digite o nome do equipamento: ")
    custo = ler_decimal("Digite o custo estimado do reparo: ", minimo=0)
    equipamentos.append({"nome": nome, "custo": custo})
    print("Equipamento cadastrado com sucesso.")


def listar_equipamentos(equipamentos):
    """Lista todos os equipamentos cadastrados e seus respectivos custos."""
    if not equipamentos:
        print("Nenhum equipamento cadastrado.")
        return
    for equipamento in equipamentos:
        print(f"{equipamento['nome']}: R$ {equipamento['custo']:.2f}")


def atualizar_equipamento(equipamentos):
    """Atualiza os dados de um equipamento já cadastrado, localizado pelo nome."""
    nome_busca = ler_texto("Digite o nome do equipamento que deseja atualizar: ")
    equipamento = buscar_equipamento(equipamentos, nome_busca)

    if equipamento is None:
        print("Equipamento não encontrado.")
        return

    equipamento["nome"] = ler_texto("Digite o novo nome: ")
    equipamento["custo"] = ler_decimal("Digite o novo custo estimado do reparo: ", minimo=0)
    print("Equipamento atualizado com sucesso.")


def excluir_equipamento(equipamentos):
    """Exclui um equipamento do cadastro, localizado pelo nome."""
    nome_busca = ler_texto("Digite o nome do equipamento que deseja excluir: ")
    equipamento = buscar_equipamento(equipamentos, nome_busca)

    if equipamento is None:
        print("Equipamento não encontrado.")
        return

    equipamentos.remove(equipamento)
    print("Equipamento excluído com sucesso.")


def exibir_maior_custo(equipamentos):
    """Identifica e exibe o equipamento que possui o maior custo estimado de reparo."""
    if not equipamentos:
        print("Nenhum equipamento cadastrado.")
        return

    maior = equipamentos[0]
    for equipamento in equipamentos:
        if equipamento["custo"] > maior["custo"]:
            maior = equipamento
    print(f"Equipamento com maior custo: {maior['nome']} (R$ {maior['custo']:.2f})")


def exibir_menu():
    """Imprime as opções do menu."""
    print("========= MENU =========")
    print("1 - Cadastrar equipamento")
    print("2 - Listar equipamentos")
    print("3 - Atualizar equipamento")
    print("4 - Excluir equipamento")
    print("5 - Exibir equipamento de maior custo")
    print("0 - Sair")


def main():
    equipamentos = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_equipamento(equipamentos)
        elif opcao == "2":
            listar_equipamentos(equipamentos)
        elif opcao == "3":
            atualizar_equipamento(equipamentos)
        elif opcao == "4":
            excluir_equipamento(equipamentos)
        elif opcao == "5":
            exibir_maior_custo(equipamentos)
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
