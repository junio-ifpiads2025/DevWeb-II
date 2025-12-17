'''
3. Mostre a data de ontem, hoje e amanhã usando timedelta.
'''

from datetime import datetime, timedelta
hoje = datetime.now()
ontem = hoje - timedelta(days=1)
amanha = hoje + timedelta(days=1)
print(f"Ontem foi {ontem.strftime('%d/%m/%Y')} e amanhã será {amanha.strftime('%d/%m/%Y')}.")