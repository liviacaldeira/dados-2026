aluno = {
    "nome": "Antônio",
    "idade": 25,
    "curso": "Programação"
}

print(aluno)
aluno["curso"] = "Programação em Python" # Modifica o curso
aluno["peso"] = 80 # Adiciona a informação de peso
aluno["ativo"] = True # Informa que o aluno está ativo usando o true como operador booleano
print(aluno["idade"], aluno["curso"])

# for a in aluno.values(): # values retorna todos os valores 
#    print(f" {a}")

aluno.update({"bairro": "Centro", "uf": "RJ"})

#print(aluno.get("nome"))

#for nome, curso in aluno.items():
   # print(nome, curso)

#for valor in aluno.values():
    #print(valor)

# --------------------------------------------------------------------------

# Criando dicionario vazio
aluno2 = {} 

aluno2 = ["nome"] = input("Digite seu nome: ")
aluno2 = ["idade"] = int(input("Digite sua idade: "))
aluno2 = ['curso'] = input("Digite o curso:")

print(aluno2)