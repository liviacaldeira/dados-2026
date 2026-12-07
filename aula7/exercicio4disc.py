notas = []
soma = 0

for i in range(4):
    nota = float(input("Digite uma nota: "))
    notas.append(nota)
    soma = nota + soma

media = soma / 4

print(f"Suas notas foram {notas[0]}, {notas[1]}, {notas[2]}, {notas[3]}, e sua média é {media}")