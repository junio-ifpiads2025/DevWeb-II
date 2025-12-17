'''
2. Crie uma função que receba uma data de nascimento no formato dd/mm/aaaa 
e retorne a idade da pessoa.
'''
from datetime import datetime
def calcular_idade(data_nascimento_str):
    data_nascimento = datetime.strptime(data_nascimento_str, "%d/%m/%Y")
    hoje = datetime.now()
    idade = hoje.year - data_nascimento.year
    if (hoje.month, hoje.day) < (data_nascimento.month, data_nascimento.day):
        idade -= 1
    return idade
