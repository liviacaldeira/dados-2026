numeros = []
# lista vazia

for i in range(10):
    # range(10): repete o processo 10 vezes

    numero = int(input("Digite um número: "))
    # entrada de dados pelo "usuário" (numeros)
    # int para declarar a entrada como n° inteiro

    numeros.append(numero)
    # adiciona o número a lista

for i in range(9, -1, -1):
    # 9 - Começar no indice 9 (ultimo elemento)
    # -1 - ir até o índice 0
    # -1 - diminuir 1 a cada repeticao

    print(numeros[i])
    # imprime o resultado 