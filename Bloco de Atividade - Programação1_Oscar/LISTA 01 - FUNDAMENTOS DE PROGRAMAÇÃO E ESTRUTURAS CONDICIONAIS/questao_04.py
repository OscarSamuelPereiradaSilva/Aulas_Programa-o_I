"""
Questão 4 - Teorema de Pitágoras.

Exibe um menu para calcular a hipotenusa (a partir dos dois catetos) ou um
cateto (a partir da hipotenusa e do outro cateto).
Conceitos: módulo math, math.sqrt(), if/elif/else.
"""

import math

print("1 - Calcular Hipotenusa")
print("2 - Calcular Cateto")

opcao = int(input("Escolha uma opção (1 ou 2): "))

if opcao == 1:
    c1 = float(input("Digite o valor do primeiro cateto: "))
    c2 = float(input("Digite o valor do segundo cateto: "))

    if c1 <= 0 or c2 <= 0:
        print("Valores inválidos. Os catetos devem ser maiores que zero.")
    else:
        # hipotenusa² = cateto1² + cateto2²
        print(f"A hipotenusa é {math.sqrt(c1 ** 2 + c2 ** 2):.2f}")

elif opcao == 2:
    hip = float(input("Digite o valor da hipotenusa: "))
    cat = float(input("Digite o valor do outro cateto: "))

    if hip <= 0 or cat <= 0:
        print("Valores inválidos. Os valores devem ser maiores que zero.")
    elif hip <= cat:
        # A hipotenusa é sempre o maior lado; caso contrário a raiz seria negativa
        print("Valores inválidos. A hipotenusa deve ser maior que o cateto.")
    else:
        # cateto² = hipotenusa² - outro cateto²
        print(f"O valor do cateto é: {math.sqrt(hip ** 2 - cat ** 2):.2f}")

else:
    print("Opção inválida. Por favor, escolha 1 ou 2.")
