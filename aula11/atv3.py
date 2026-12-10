#zip - combina listas

nomes = ['Carlos', 'Adriano', 'Maria']
idades = [11,21,45]
dicionario = dict(zip(nomes,idades)) # dict transforma as lista em um dicionario e zip junta as listas

print(dicionario)

tupla = tuple(zip(nomes,idades))
print(tupla)

lista = list(zip(nomes,idades))
print(lista)

#-------------------------------------------------- 

usuario1 = {
    "nome":"Mariana",
    "idade":30,
    "endereco":{"rua":"Rua Bingen", "bairro":"Bingen"}
}

usuario2 = {
    "nome":"Juliana",
    "idade":37,
    "endereco":{"rua":"Rua Lima", "bairro":"Limeira"}
}

lista2 = list(zip(usuario1.keys(),usuario1.values()))
print(lista2)