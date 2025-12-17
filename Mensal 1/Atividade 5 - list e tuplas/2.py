#2.  Dada uma lista de strings, crie uma nova lista contendo apenas as palavras que possuem todas as suas letras em maiúsculo e que têm um comprimento maior que 4.

# Entrada: ['PYTHON', 'java', 'JAVASCRIPT', 'C', 'RUBY']
# Saída: ['PYTHON', 'JAVASCRIPT']

input = ['PYTHON','java','JAVASCRIPT','C','RUBY']
result = []
for l in input:
    if l.isupper() and len(l)  > 4:
        result.append(l)

print(result)