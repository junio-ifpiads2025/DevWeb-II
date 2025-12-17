'''
3. Desenvolva um programa que receba uma lista de compras (produto e quantidade) e crie um 
dicionário representando o carrinho de compras.

'''

lista_compras = [
    ("maçã", 2),
    ("banana", 5),
    ("laranja", 3)
]

carrinho_compras = {}
for produto, quantidade in lista_compras:
    carrinho_compras[produto] = quantidade
print(carrinho_compras)