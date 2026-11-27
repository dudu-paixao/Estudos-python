nota1 = float(input("primeira nota: "))
nota2 = float(input("segunda nota: "))
media = (nota1 + nota2) / 2 
print(f"média: {media:.1f}")
if media >= 7: 
    print("aprovado")
else: 
    print("em recuperação")