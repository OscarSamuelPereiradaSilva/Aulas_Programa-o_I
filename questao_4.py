import math

print("1 - Calcular Hipotenusa")
print("2 - Calcular Cateto")

opcao = int(input("Escolha uma opção (1 ou 2): "))

if opcao == 1:
    c1 = float(input("Digite o valor do primeiro cateto: "))
    c2 = float(input("Digite o valor do segundo cateto: "))
    print(f"A hipotenusa é {math.sqrt(c1**2 + c2**2):.2f}")

elif opcao == 2:
    hip = float(input("Digite o valor da hipotenusa: "))
    cat = float(input("Digite o valor do outro cateto: "))
    print(f"O valor do cateto é: {math.sqrt(hip**2 - cat**2):.2f}")

else: 
    print("Opção inválida. Por favor, escolha 1 ou 2.")

