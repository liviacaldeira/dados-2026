temperaturas = []
# lista vazia para armazenar as temperaturas 

meses = [
    "Janeiro", "Fevereiro", "Março", "Abril",
    "Maio", "Junho", "Julho", "Agosto",
    "Setembro", "Outubro", "Novembro", "Dezembro"
]
#lista com o nome dos meses

for i in range(12):
# Repete a instrução pelo n° de range (faixa)

    temperatura = float(input("Digite a temperatura média do mês: "))
    # entrada de dados pelo "usuario" - valores de medias de temperatura

    temperaturas.append(temperatura)
    # armazena as temperaturas informadas do usuario na lista temperaturas 

media = sum(temperaturas) / len(temperaturas)
# calcula a media dividindo a soma(sum) das temperaturas pela quantidade de meses (len)

print("Média anual:", media)
# imprime a media anual 

for i in range(12):
 # Repete a instrução pelo n° de range (faixa)

    if temperaturas[i] > media:
    # verifica se a temperatura do mes atual for maior que a media anual

        print(meses[i], "-", temperaturas[i], "°C")
        # mostra o nome do mês correspondente e sua temperatura