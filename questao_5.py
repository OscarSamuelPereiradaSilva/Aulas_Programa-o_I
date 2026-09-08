digito = int(input("Digite o último dígito da placa: "))
portao = "A" if digito % 2 == 0 else "B" 
paridade = "par" if digito % 2 == 0 else "ímpar"

print(f"O número {digito} é {paridade}. O veículo deve ultilizar o Portão {portao}.")