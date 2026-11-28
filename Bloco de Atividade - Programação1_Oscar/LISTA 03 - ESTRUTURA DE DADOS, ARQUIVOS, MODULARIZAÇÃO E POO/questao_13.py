"""
Questão 13 - Conversor de temperatura.

Converte temperaturas entre Celsius, Fahrenheit e Kelvin, e permite fazer
várias conversões seguidas.
Correções: a pergunta "Deseja continuar?" agora aceita "S"/"s" (antes só "s"
continuava) e a temperatura é validada pelo zero absoluto de cada escala.
"""

# Escala de origem de cada opção do menu
ESCALA_ORIGEM = {"1": "C", "2": "C", "3": "F", "4": "F", "5": "K", "6": "K"}

# Menor temperatura possível em cada escala (zero absoluto)
ZERO_ABSOLUTO = {"C": -273.15, "F": -459.67, "K": 0}


def ler_decimal(mensagem, minimo=None, maximo=None):
    """Lê um número decimal, repetindo até a entrada ser válida."""
    while True:
        try:
            valor = float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor deve ser maior ou igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"O valor deve ser menor ou igual a {maximo}.")
        else:
            return valor


def exibir_menu():
    """Imprime as opções de conversão."""
    print("1 - Celsius para Fahrenheit")
    print("2 - Celsius para Kelvin")
    print("3 - Fahrenheit para Celsius")
    print("4 - Fahrenheit para Kelvin")
    print("5 - Kelvin para Celsius")
    print("6 - Kelvin para Fahrenheit")


def converter(opcao, temperatura):
    """Converte a temperatura conforme a opção escolhida e retorna o resultado."""
    if opcao == "1":
        return temperatura * 9 / 5 + 32
    elif opcao == "2":
        return temperatura + 273.15
    elif opcao == "3":
        return (temperatura - 32) * 5 / 9
    elif opcao == "4":
        return (temperatura - 32) * 5 / 9 + 273.15
    elif opcao == "5":
        return temperatura - 273.15
    else:  # opção 6
        return (temperatura - 273.15) * 9 / 5 + 32


def perguntar_continuar():
    """Pergunta se deseja nova conversão; retorna True para 's' e False para 'n'."""
    while True:
        resposta = input("Deseja realizar uma nova conversão? (s/n): ").strip().lower()
        if resposta == "s":
            return True
        if resposta == "n":
            return False
        print("Resposta inválida. Digite s ou n.")


def main():
    continuar = True

    while continuar:
        exibir_menu()
        opcao = input("Escolha a conversão desejada: ").strip()

        if opcao in ESCALA_ORIGEM:
            # A escolha vem antes da temperatura, pois o limite depende da escala
            minimo = ZERO_ABSOLUTO[ESCALA_ORIGEM[opcao]]
            temperatura = ler_decimal("Digite a temperatura: ", minimo=minimo)
            print(f"Resultado: {converter(opcao, temperatura):.2f}")
        else:
            print("Opção inválida.")

        continuar = perguntar_continuar()


if __name__ == "__main__":
    main()
