# Estudos do dia 26/11/2026

nome = input("Digite o seu nome: ")
idade = int(input("Digite a sua idade: ")) # "int" está declarando a variável como inteiro
altura = float(input ("Digite sua altura: "))


print(f" {nome} tem {idade} anos de idade") # f é para especifiicar que é formatção e as {} para trazer as variáveis
print(type(nome), type(idade))

print("O nome do aluno é %s, ele tem a idade %d e a altura de %.2f" %(nome,idade,altura)) # %.2f é para duas casas decimais