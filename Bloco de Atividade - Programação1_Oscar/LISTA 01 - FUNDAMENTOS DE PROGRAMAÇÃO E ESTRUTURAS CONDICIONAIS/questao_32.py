"""
Questão 32 - Índice de Massa Corporal (IMC).

Lê peso e altura, calcula o IMC e exibe a classificação.
Fórmula: IMC = peso / altura²
"""

peso = float(input("Digite o peso (kg): "))
altura = float(input("Digite a altura (m): "))

if peso <= 0 or altura <= 0:
    # Altura zero causaria divisão por zero
    print("Valores inválidos. Peso e altura devem ser maiores que zero.")
else:
    imc = peso / (altura ** 2)

    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25:
        classificacao = "Peso normal"
    elif imc < 30:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obesidade"

    print(f"IMC: {imc:.2f}")
    print(f"Classificação: {classificacao}")
