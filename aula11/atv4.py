a = {1,2,3,4}
b = {3,4,5,6}

# União
print(a | b) # | pipe para unir
print(a.union(b)) # ou union para unir

# Diferença
print(a-b) # o que  possui no a e não possui no b 
print(b.difference(a)) # ou pode usar difference para fazer  o mesmo

# Interseção
print(a&b) # n°s em comum entre a e b 
print(a.intersection(b)) # outra forma de fazer o mesmo

# Elementos que pertencem somente a um conjunto em não se repetem em ambos
print(a^b)

# Verifica se todos os elementos de a estão contidos em b
print(a<=b)
print(a.issubset(b)) # saber se a é subconjunto de b (se os elementos de b estão em a)