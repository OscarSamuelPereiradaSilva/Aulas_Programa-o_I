l1 = float(input("Digite o valor do lado L1"))
l2 = float(input("Digite o valor do lado L2"))
l3 = float(input("Digite o valor do lado L3"))

if l1 < l2 + l3 and l2 < l1 + l3 and l3 < l1 + l2:
    print("Os lados formam um triângulo.")
    print("O tringulo é equilatero." if l1 == l2 == l3 else "O triângulo é isósceles." if l1 == l2 or l1 == l3 or l2 == l3 else "O triângulo é escaleno.")
    
else:
    print("Os valores não formam um triangulo.")

