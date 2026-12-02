nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser prourado: ")

for nome in nomes:
   if procurar.lower() == nome.lower(): # (poderia ser upper também) lower converte todos os caracteres maiúsculos de uma string em minúsculas
        print("Nome encontrado!")
        break
else:
    print("Nome não encontrado.")