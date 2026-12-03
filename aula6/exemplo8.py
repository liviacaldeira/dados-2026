paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome de um país: ")

for i in paises:
    if pais.lower() == i.lower():
        print ("País encontrado!")
        break
else:
    print("País não encontrado")