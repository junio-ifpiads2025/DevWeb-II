#3. Dada uma tupla contendo pares de números, retorne a soma de todos os segundos elementos de cada par.
# Entrada: ((1, 2), (3, 4), (5, 6))
# Saída: 12 (2 + 4 + 6)

tupla = ((1, 2), (3, 4), (5, 6))
result = 0;

for subtupla in tupla:
    result += subtupla[1]

print(result);
