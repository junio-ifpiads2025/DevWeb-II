'''
Exercício 1**: Crie um arquivo `produtos.csv` que armazene o nome e preço de produtos. 
Depois, faça um programa que leia esse arquivo e calcule o preço médio. 

'''

import csv

with open('produtos.csv', mode='r',encoding="utf-8") as file:
    reader = csv.DictReader(file);
    precos = []
    for row in reader:
        preco = float(row['Preço'].replace('$', ''))
        precos.append(preco)
    media = sum(precos) / len(precos) if precos else 0
    print(f"Preço médio: {media:.2f}")
