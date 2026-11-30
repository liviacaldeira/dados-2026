# Calcula média

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1+nota2)/2

print(f"A sua média é de: {media:.1f}") # .1f para designar uma casa decimal

if media >=9:
    print("Aprovado com louvor!")
elif media >=7:
    print ("Aprovado")
elif media >=5:
    print ("Recuperação")
else:
    print("Reprovado")