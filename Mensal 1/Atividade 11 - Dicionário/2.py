'''
2. Crie um programa que calcule a média das notas de alunos e armazene os resultados em um 
dicionário onde as chaves são os nomes dos alunos e os valores são suas respectivas médias.
'''

n = int(input("Quantos alunos você quer adicionar? "))
medias_alunos = {}
for _ in range(n):
    nome = input("Nome do aluno:")
    notas = input("Notas do aluno (separadas por espaço): ")
    lista_notas = [float(nota) for nota in notas.split()]
    media = sum(lista_notas) / len(lista_notas)
    medias_alunos[nome] = media

print(medias_alunos)