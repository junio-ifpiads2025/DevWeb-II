'''
4 Você recebeu a string "2025-05-10 14:30".
Converta para um objeto datetime e exiba apenas a hora (14:30).
'''

from datetime import datetime
data_str = "2025-05-10 14:30"
data_obj = datetime.strptime(data_str, "%Y-%m-%d %H:%M")
hora_formatada = data_obj.strftime("%H:%M")
print(f"A hora é {hora_formatada}")