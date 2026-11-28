"""
Questão 30 (parte 2) - Calculadora que usa o módulo funcoes.calc.

Exibe um menu de operações, lê dois números e mostra o resultado, chamando as
funções importadas do módulo funcoes/calc.py.
Para executar, rode este arquivo de dentro da pasta questao_30:
    python calculadora.py
Conceitos: modularização (import de módulo/pacote), menu e funções.
Correção: divisão (normal, inteira e resto) por zero agora é tratada.
"""

from funcoes.calc import somar, subtrair, multiplicar, dividir, divisao_inteira, resto_divisao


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
    """Imprime as operações disponíveis."""
    print("========= CALCULADORA =========")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Divisão inteira")
    print("6 - Resto da divisão")


def main():
    exibir_menu()
    opcao = input("Escolha a operação desejada: ").strip()

    if opcao not in ("1", "2", "3", "4", "5", "6"):
        print("Opção inválida.")
        return

    numero1 = ler_decimal("Digite o primeiro número: ")
    numero2 = ler_decimal("Digite o segundo número: ")

    # As opções 4, 5 e 6 dividem pelo segundo número, que não pode ser zero
    if opcao in ("4", "5", "6") and numero2 == 0:
        print("Operação inválida: não é possível dividir por zero.")
        return

    # Chama a função correspondente à operação escolhida
    if opcao == "1":
        resultado = somar(numero1, numero2)
    elif opcao == "2":
        resultado = subtrair(numero1, numero2)
    elif opcao == "3":
        resultado = multiplicar(numero1, numero2)
    elif opcao == "4":
        resultado = dividir(numero1, numero2)
    elif opcao == "5":
        resultado = divisao_inteira(numero1, numero2)
    else:  # opção 6
        resultado = resto_divisao(numero1, numero2)

    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
