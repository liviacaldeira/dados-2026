'''paises = ["Brasil", "EUA", "China", "Chile", "Bolívia"]
pais = input("Inisira o país que será removido da lista: ")

if pais in paises:
    paises.remove(pais)
else:
    print("País não encontrado.")

print(paises)'''


# Corrigir - reconhecer maiusculas e minusculas 

paises = ["Brasil", "Estado Unidos", "China", "Chile", "Bolívia"]
print (paises)
pais = input("Insira o pais que será removido da lista: " )

for i in paises:
    if i.upper () == pais.upper():
        paises.remove(pais)
        break
else:    
    print ("país nao encontrado")
print(paises)