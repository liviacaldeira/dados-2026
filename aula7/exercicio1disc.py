frutas = ["Melancia", "Ameixa", "Morango", 'Cereja']

for i in range(len(frutas)): 
    # for: percorre os elementos
    # range(len(frutas)): percorre os índices da lista (0, 1, 2 e 3).

    frutas[i] = frutas[i].strip().upper()
    # strip(): remove espaços no início e no final do texto.
    # upper(): transforma todas as letras em maiúsculas.
    # frutas[i] =: substitui o elemento original pelo texto modificado.

print(frutas)