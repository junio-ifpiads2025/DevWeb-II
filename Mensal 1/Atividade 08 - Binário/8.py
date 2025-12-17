'''
Gere 1 byte em binário e mostre o valor em decimal do número gerado.
'''

import random

numero = random.getrandbits(8)
print(f'Número em binário: {numero:08b}')
print(f'Número em decimal: {numero}')