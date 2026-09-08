valor_fincanciado = float(input("Digite o valor do financiamento (R$): "))
taxa_mensal = float(input("Digite a taxa de juros mensal (%): "))
meses = float(input("Digite a quantidade de meses do financiamento: "))

juros = valor_fincanciado * (taxa_mensal / 100) * meses

print(f"Juros acumulados: R$ {juros: .2f}")
print(f"Montante total a ser pago: R$ {valor_fincanciado + juros: .2f}")
