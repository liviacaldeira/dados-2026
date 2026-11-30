# Se a hora estiver entre 8-12 
# HORÁRIO COMERCIAL
# Se a hora estiver entre 13-14
# HORÁRIO DE ALMOÇO

hora = int(input("Digite a hora (0 a 23): "))

if hora < 0 or hora > 23:
    print("Hora inválida. Digite um valor entre 0 e 23.")
elif hora >= 8 and hora <= 12:
    print("Horário comercial")
elif hora >=13 and hora<=14:
    print("Horário almoco!")
elif hora >= 15 and hora <= 18:
    print("Horário comercial")    
else:
    print("Fora do horário comercial")





#a = 1
#b = 2
#c = a==1 and b==2 and b<0
#print(c)