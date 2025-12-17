##1. Dada uma lista de números, retorne os números que aparecem mais de uma vez sem repetir o resultado.

# Entrada: [1, 2, 3, 4, 5, 3, 2, 6, 1] # Saída: [1, 2, 3]

lista = [1, 2, 3, 4, 5, 3, 2, 6, 1]
duplicados = set()
vistos = []

for i in lista:
    if i in vistos:
        duplicados.add(i)
    else:
        vistos.append(i)

resultado = list(duplicados)
print(resultado)

