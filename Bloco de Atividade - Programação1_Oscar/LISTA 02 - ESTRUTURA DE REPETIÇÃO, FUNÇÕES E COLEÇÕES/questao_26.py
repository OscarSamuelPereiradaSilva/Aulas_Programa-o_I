"""
Questão 26 - Comissão de 10% sobre um serviço.

Lê o valor de um serviço e calcula a comissão de 10%.
Conceitos: funções, constante, validação de entrada e formatação com f-string.
"""

TAXA_COMISSAO = 0.10  # 10%


def ler_valor(mensagem):
    """Lê um valor decimal maior ou igual a zero."""
    while True:
        try:
            valor = float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue
        if valor < 0:
            print("O valor não pode ser negativo.")
            continue
        return valor


def calcular_comissao(valor_servico):
    """Retorna a comissão sobre o valor do serviço."""
    return valor_servico * TAXA_COMISSAO


def main():
    valor_servico = ler_valor("Digite o valor do serviço: ")
    comissao = calcular_comissao(valor_servico)
    print(f"Valor da comissão: R$ {comissao:.2f}")


if __name__ == "__main__":
    main()
