"""
Questão 29 - Autorização de acesso.

O acesso é autorizado somente se a frequência for de pelo menos 75% E a média
for de pelo menos 7,0.
Conceitos: operador lógico and.
"""

frequencia = float(input("Digite a frequência do estudante (%): "))
media = float(input("Digite a média do estudante: "))

if frequencia < 0 or frequencia > 100 or media < 0 or media > 10:
    print("Valores inválidos. Frequência: 0 a 100. Média: 0 a 10.")
elif frequencia >= 75 and media >= 7.0:
    print("Acesso autorizado.")
else:
    print("Acesso negado.")
