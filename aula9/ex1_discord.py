"""1)Analise a tupla
numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
Faça um programa que informe:
Quantidade de elementos:
Maior número:
Menor número:
Soma:
Média:
Quantidade de pares:
Quantidade de ímpares:
Quantidade de números maiores que 20:
Quantidade de números menores que 10:"""

numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

quantidade = 0
maior = numeros[0]
menor = numeros[0]

for n in numeros:
    quantidade = quantidade + 1

    if n > maior:
        maior = n

    if n < menor:
        menor = n


print(f"A quantidade de elementos nesta tupla é: {quantidade}")
print(f"O maior n° desta tupla é: {maior}")
print(f"O menor n° desta tupla é: {menor}")

# ------------------------------------------------------------

total = 0

for n in numeros:
    total = total + n 

print(f"O total da soma de todos os elemnetos é: {total}")

# ------------------------------------------------------------

media = total/quantidade
print(f"A media dos n°s desta tupla é: {media}")

# ------------------------------------------------------------

pares = 0
impares = 0 

for n in numeros:

    if n %2 == 0:
         pares = pares + 1
    else:
        impares = impares + 1

print(f"A quantidade de n°s pares desta tupla são: {pares}")
print(f"A quantidade de n°s impares desta tupla são: {impares}")

# ------------------------------------------------------------

maior_20 = 0
menor_10 = 0 

for n in numeros:

    if n > 20:
         maior_20 = maior_20 + 1

    if n < 10:
        menor_10 = menor_10 + 1 

print(f"Quantidade de n°s maiores que 20: {maior_20}")
print(f"Quantidade de n°s menores que 10: {menor_10}")