"""
Questão 5 - Portão de acesso pelo final da placa.

Lê o último dígito da placa de um veículo: se for par, usa o Portão A;
se for ímpar, usa o Portão B.
Conceitos: operador módulo (%), expressão condicional (if/else em uma linha).
"""

digito = int(input("Digite o último dígito da placa: "))

if digito < 0 or digito > 9:
    print("Dígito inválido. Digite um número de 0 a 9.")
else:
    # Número par tem resto 0 na divisão por 2
    portao = "A" if digito % 2 == 0 else "B"
    paridade = "par" if digito % 2 == 0 else "ímpar"

    print(f"O número {digito} é {paridade}. O veículo deve utilizar o Portão {portao}.")
