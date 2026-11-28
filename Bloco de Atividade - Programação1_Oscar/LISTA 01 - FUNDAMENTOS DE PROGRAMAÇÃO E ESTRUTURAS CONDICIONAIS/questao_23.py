"""
Questão 23 - Calculadora simples.

Lê dois valores e uma operação (+, -, *, /) e exibe o resultado.
Conceitos: estrutura match/case (Python 3.10 ou superior) e tratamento da
divisão por zero.
"""

valor1 = float(input("Digite o primeiro valor: "))
valor2 = float(input("Digite o segundo valor: "))
operacao = input("Escolha a operação (+, -, *, /): ")

match operacao:
    case "+":
        print(f"Resultado: {valor1 + valor2}")
    case "-":
        print(f"Resultado: {valor1 - valor2}")
    case "*":
        print(f"Resultado: {valor1 * valor2}")
    case "/":
        if valor2 == 0:
            # Evita divisão por zero
            print("Operação inválida: não é possível dividir por zero.")
        else:
            print(f"Resultado: {valor1 / valor2}")
    case _:
        # O "_" representa qualquer outro valor (caso padrão)
        print("Operação inválida.")
