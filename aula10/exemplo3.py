"""def soma(a, b, c):
    resultado = a+b+c
    return resultado"""

# resultado = soma(20, 40, 10)
# print(resultado)

def soma(a, b, c):
    return a+b+c

print(f"Resultado: {soma(20,40,10)}")

#----------------------------------------------------

def cadastro (nome:str, idade:int):
    print(nome, idade)

cadastro(nome = "Lívia", idade = 21)

#Parãmetros com valor default 
def saudar (nome="Vistante"):
    print(nome)

saudar()
saudar("Liv")