joao = {'Maria', 'Pedro', 'Lucas', 'Julia'}
marina = {'Pedro', 'Julia', 'Amanda','Carlos'}

# Quem ambos seguem
print(joao & marina) # ou (joao.intersection(marina))

# Quem apenas Marina segue e João não 
print(marina - joao)

# Quantas pessoas diferentes são seguidas pelos dois? Resp: 6
print(marina.union(joao)) # ou (len (joao | marina))
