# Exemplo de tupla
# OBS: Tuplas são imutáveis 

pessoa = ("João", 23, "Solteiro", ("Programador", "Java"))
#           0     1        2             3
#                                        0           1
print(type(pessoa)) # tipo 
print(len(pessoa))  # n° de elementos da tupla (tamanho da lista)
print(pessoa[0], pessoa [1], pessoa[2], pessoa[3][0]) 

print(id(pessoa)) # id mostra o endereço de memória (onde está alocada)
pessoa_antiga = pessoa
pessoa = pessoa + ('joao@gmail.com',) # acaba por criar uma nova tupla e não altera a tupla anterior (observa-se que os IDs são diferentes)
print(id(pessoa))
print(pessoa_antiga)
print(pessoa)
