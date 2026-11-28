"""
Questão 28 - Quadrante de um ponto no plano cartesiano.

Lê as coordenadas x e y de um ponto e informa em qual quadrante ele está.
Se x ou y for zero, o ponto está sobre um eixo (ou na origem).
"""

x = float(input("Digite o valor de x: "))
y = float(input("Digite o valor de y: "))

if x > 0 and y > 0:
    print("Primeiro Quadrante")
elif x < 0 and y > 0:
    print("Segundo Quadrante")
elif x < 0 and y < 0:
    print("Terceiro Quadrante")
elif x > 0 and y < 0:
    print("Quarto Quadrante")
else:
    print("O ponto está localizado em um dos eixos ou na origem.")
