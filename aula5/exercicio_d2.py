maiores = 0
menores = 0

quantidade = int(input("Quantas pessoas deseja cadastrar? "))

for i in range(quantidade):
    idade = int(input(f"Digite a idade da {i + 1}ª pessoa: "))

    if idade >= 18:
        maiores += 1
    else:
        menores += 1

print("\nResultado:")
print(f"Quantidade de pessoas maiores de idade: {maiores}")
print(f"Quantidade de pessoas menores de idade: {menores}")