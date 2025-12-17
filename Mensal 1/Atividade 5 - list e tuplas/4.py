
#4. Dada uma lista de tuplas, converta-a em uma lista de listas e, em seguida, aplique uma modificação: adicione 10 ao segundo elemento de cada sub-lista.

# Entrada: [(1, 2), (3, 4), (5, 6)]     # Saída: [[1, 12], [3, 14], [5, 16]]

tupla = [(1, 2), (3, 4), (5, 6)]
lista = []
for subtupla in tupla:
    lista.append(list(subtupla))
for sublista in lista:
    sublista[1] += 10
print(lista);