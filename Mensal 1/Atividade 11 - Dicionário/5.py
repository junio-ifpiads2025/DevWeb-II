'''
5. Escreva um programa que receba uma data de nascimento (dia, mês, ano) e 
retorne o signo da pessoa usando um dicionário.

'''
signos = {
    "Áries": ((21, 3), (19, 4)),
    "Touro": ((20, 4), (20, 5)),
    "Gêmeos": ((21, 5), (20, 6)),
    "Câncer": ((21, 6), (22, 7)),
    "Leão": ((23, 7), (22, 8)),
    "Virgem": ((23, 8), (22, 9)),
    "Libra": ((23, 9), (22, 10)),
    "Escorpião": ((23, 10), (21, 11)),
    "Sagitário": ((22, 11), (21, 12)),
    "Capricórnio": ((22, 12), (19, 1)),
    "Aquário": ((20, 1), (18, 2)),
    "Peixes": ((19, 2), (20, 3)) 
}

from datetime import datetime

data_nascimento = datetime.strptime(input("Digite sua data de nascimento (DD/MM/AAAA): "), "%d/%m/%Y")
dia = data_nascimento.day
mes = data_nascimento.month

for signo, (inicio, fim) in signos.items():
    if (mes == inicio[1] and dia >= inicio[0]) or (mes == fim[1] and dia <= fim[0]):
        print(f"Seu signo é: {signo}")
        break