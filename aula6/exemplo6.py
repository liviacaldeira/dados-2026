frutas = ["morango", "tangerina", "abacaxi", "uva"]

# for tradicional
for i in range(len(frutas)):
    print(i, frutas[i])

# usando enumerate
for indice, fruta in enumerate(frutas):
    print(indice, fruta)