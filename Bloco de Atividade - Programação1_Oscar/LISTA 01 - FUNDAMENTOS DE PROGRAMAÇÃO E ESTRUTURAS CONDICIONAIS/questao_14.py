"""
Questão 14 - Valor da compra com desconto percentual.

Lê o preço unitário, a quantidade e o desconto (%) e calcula o valor a pagar.
Correção: o desconto é informado em porcentagem, então deve ser aplicado sobre
o total (e não subtraído diretamente como se fosse um valor em reais).
"""

preco_unitario = float(input("Digite o preço unitário do produto (R$): "))
quantidade = int(input("Digite a quantidade adquirida: "))
desconto = float(input("Digite o valor do desconto (%): "))

if preco_unitario < 0 or quantidade < 0:
    print("Valores inválidos. Preço e quantidade não podem ser negativos.")
elif desconto < 0 or desconto > 100:
    print("Desconto inválido. Digite um valor entre 0 e 100.")
else:
    subtotal = preco_unitario * quantidade
    # Valor do desconto = subtotal x (desconto / 100)
    total = subtotal - subtotal * (desconto / 100)

    print(f"Valor a ser pago: R$ {total:.2f}")
