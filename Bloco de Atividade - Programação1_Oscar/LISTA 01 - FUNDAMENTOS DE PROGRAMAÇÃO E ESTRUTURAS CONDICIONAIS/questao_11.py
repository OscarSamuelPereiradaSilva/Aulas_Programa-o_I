"""
Questão 11 - Financiamento com juros simples.

Lê o valor financiado, a taxa de juros mensal (%) e a quantidade de meses.
Calcula os juros acumulados e o montante total a ser pago.
Fórmula (juros simples): juros = valor x (taxa / 100) x meses
"""

valor_financiado = float(input("Digite o valor do financiamento (R$): "))
taxa_mensal = float(input("Digite a taxa de juros mensal (%): "))
meses = int(input("Digite a quantidade de meses do financiamento: "))

if valor_financiado < 0 or taxa_mensal < 0 or meses < 0:
    print("Valores inválidos. Digite valores maiores ou iguais a zero.")
else:
    # A taxa é dividida por 100 para converter de porcentagem para decimal
    juros = valor_financiado * (taxa_mensal / 100) * meses
    montante = valor_financiado + juros

    print(f"Juros acumulados: R$ {juros:.2f}")
    print(f"Montante total a ser pago: R$ {montante:.2f}")
