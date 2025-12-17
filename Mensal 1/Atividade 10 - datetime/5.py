'''
5. Faça um programa que calcule quantos dias faltam para o próximo Natal (25/12 do ano atual).
'''

from datetime import datetime
hoje = datetime.now()
natal = datetime(hoje.year, 12, 25)
if hoje > natal:
    natal = datetime(hoje.year + 1, 12, 25)
dias_faltando = (natal - hoje).days
print(f"Faltam {dias_faltando} dias para o próximo Natal.")