frutas = ["morango", "tagerina", "abacaxi", "uva"]

frutas = frutas + ["carambola"]
frutas.append("laranja") # insere o elemento no final da lista 
frutas.insert(0,"banana") # insere o elemento no início da lista 
frutas.append(input("Digite uma fruta: "))
frutas.remove("uva") # remove o elemento  - poderia utilizar o del ou pop tambem (depende da situação)
print(frutas)