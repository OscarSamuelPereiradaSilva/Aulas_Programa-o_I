preco_unitario = float(input("Digite o preço unitario do produto (R$): "))
quantidade = float(input("Digite a quantidade adquirida: "))
desconto = float(input("Digite o valor do desconto (%): "))

total = preco_unitario * quantidade - desconto 

print(f"Valor a ser pago: R$ {total: .2f}")