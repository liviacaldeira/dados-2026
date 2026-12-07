times = ("Flamengo","Vasco","Botafogo","Fluminense","América","Serrano")

# print(sorted(times)) - ordem crescente
# print(tuple(reversed(times))) - ordem inversa
print(sorted(times, reverse=True)) # ordem decrescente

times2 = (
    (1, "Flamengo"),
    (2, "Vasco"),
    (3, "Botafogo"),
    (4, "Fluminense"),
    (5, "América"),
    (6, "Serrano")
)

print(sorted(times2, key = lambda time:time[0], reverse=True))
