'''
1. Crie um programa que exiba a data e hora atual no formato:
Hoje é 18/09/2025 e agora são 11:40

'''

from datetime import datetime

data_hora_atual = datetime.now()
data_formatada = data_hora_atual.strftime("%d/%m/%Y")
hora_formatada = data_hora_atual.strftime("%H:%M")

print(f"Hoje é {data_formatada} e agora são {hora_formatada}")