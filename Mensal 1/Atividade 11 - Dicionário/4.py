'''
4. Faça um programa que receba o nome de vários convidados para uma festa e armazene a 
quantidade de vezes que cada nome aparece em um dicionário.

'''

convidados = ["Ana", "Bruno", "Carlos", "Ana", "Bruno", "Ana"]
contagem_convidados = {}
for convidado in convidados:
    contagem_convidados[convidado] = contagem_convidados.get(convidado, 0) + 1

print(contagem_convidados)
