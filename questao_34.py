import math

a = float(input("Digite o coeficiente a: "))
b = float(input("Digite o coeficiente b: "))
c = float(input("Digite o coeficiente c: "))

delta = b ** 2 - 4 * a * c

if delta < 0:
    print("Não há raízes reais.")
elif delta == 0:
    print(f"Raiz única: {-b / (2 * a):.2f}")
else:
    raiz_delta = math.sqrt(delta)
    x1 = (-b + raiz_delta) / (2 * a)
    x2 = (-b - raiz_delta) / (2 * a)
    print(f"Raízes reais: {x1:.2f} e {x2:.2f}")
    