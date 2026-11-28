"""
Questão 20 - Menu do Sistema de Gerenciamento Acadêmico.

Exibe um menu repetidamente até o usuário escolher sair. Cada opção apenas
informa qual foi selecionada (as funcionalidades serão implementadas depois).
Conceitos: while True, break, if/elif/else e funções.
"""


def exibir_menu():
    """Imprime as opções do menu."""
    print("========= SISTEMA ACADÊMICO =========")
    print("1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Alterar situação")
    print("0 - Sair")
    print("=" * 37)


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("Opção Cadastrar estudante selecionada.")
        elif opcao == "2":
            print("Opção Listar estudantes selecionada.")
        elif opcao == "3":
            print("Opção Alterar situação selecionada.")
        elif opcao == "0":
            print("Encerrando o sistema...")
            break  # interrompe o laço e encerra o programa
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
