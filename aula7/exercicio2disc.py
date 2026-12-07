numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

pares = []
# lista vazia para armazenar os números pares.

for i in numeros:
    # percorre cada número da lista

    if i % 2 == 0:
        # verifica pelo resto da divisão por 2 se o número é par (resto=0)

        pares.append(i)
        # adiciona o numero a nova lista

print(pares)
# resultado impresso