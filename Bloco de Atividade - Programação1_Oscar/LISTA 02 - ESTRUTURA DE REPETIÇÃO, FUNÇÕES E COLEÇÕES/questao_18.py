"""
Questão 18 - Inventário de equipamentos.

Cadastra equipamentos em um dicionário aninhado: a chave principal é o número
de patrimônio e o valor é outro dicionário com os dados do equipamento.
Conceitos: dicionário aninhado, laços for e funções.
"""


def ler_inteiro(mensagem, minimo=None):
    """Lê um inteiro do usuário, repetindo até a entrada ser válida."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor deve ser maior ou igual a {minimo}.")
            continue
        return valor


def cadastrar_inventario(quantidade):
    """Retorna o inventário {patrimonio: {dados do equipamento}}."""
    inventario = {}
    for _ in range(quantidade):
        patrimonio = input("Digite o número de patrimônio: ")
        inventario[patrimonio] = {
            "equipamento": input("Digite o nome do equipamento: "),
            "marca": input("Digite a marca: "),
            "situacao": input("Digite a situação (Funcionando/Em manutenção): "),
        }
    return inventario


def exibir_inventario(inventario):
    """Imprime cada equipamento com seus dados."""
    for patrimonio, dados in inventario.items():
        print(f"Patrimônio: {patrimonio}")
        for chave, valor in dados.items():
            print(f"{chave}: {valor}")


def main():
    quantidade = ler_inteiro("Quantos equipamentos deseja cadastrar? ", minimo=0)
    inventario = cadastrar_inventario(quantidade)
    exibir_inventario(inventario)


if __name__ == "__main__":
    main()
