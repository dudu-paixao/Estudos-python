numero = int(input("digita um número inteiro positivo: "))
while numero <= 0:
    print("valor inválido! o número tem quer ser maior que zero. ")
    numero = int(input("tente novamente: "))
    print(f"\ntabuada do {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")