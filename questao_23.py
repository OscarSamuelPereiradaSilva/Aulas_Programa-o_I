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
        print(f"Resultado: {valor1 / valor2}")
    case _:
        print("Operação inválida.")
