"""
Cenário
Criaremos um sistema que simula uma lista de alunos com notas geradas aleatoriamente e, 
com base na média, classifica os alunos em "Aprovado" ou "Reprovado". 
O sistema também registra a data de avaliação.

Passo a Passo
Crie o dicionário base com os dados dos alunos.
Transforme Dicionário em Json
Use o random para gerar as notas.
Calcule a média com math.
Registre a data da avaliação usando datetime.
Classifique os alunos com base na média.

"""
import json
import random
import math
from datetime import datetime

alunos = {
    1: {"Nome": "Ana Silva","Notas": [], "Data_valiacao":"","Status": "","Media": 0},
    2: {"Nome": "Bruno Souza","Notas": [], "Data_valiacao": "","Status": "","Media": 0},
    3: {"Nome": "Carla Mendes","Notas": [], "Data_valiacao": "","Status": "","Media": 0},
    4: {"Nome": "Daniel Oliveira","Notas": [], "Data_valiacao": "","Status": "","Media": 0},
    5: {"Nome": "Eva Costa","Notas": [], "Data_valiacao": "","Status": "","Media": 0},
    6: {"Nome": "Felipe Rocha","Notas": [], "Data_valiacao": "","Status": "","Media": 0},
    7: {"Nome": "Gabriela Lima","Notas": [], "Data_valiacao": "","Status": "","Media": 0}
}


for aluno_id, dados in alunos.items():
    notas = [round(random.uniform(0, 10), 1) for _ in range(3)]
    alunos[aluno_id]["Notas"] = notas
    media = round(math.fsum(notas) / len(notas), 1)
    alunos[aluno_id]["Media"] = media
    alunos[aluno_id]["Data_valiacao"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if alunos[aluno_id]["Media"] >= 7:
        alunos[aluno_id]["Status"] = "Aprovado"
    else:
        alunos[aluno_id]["Status"] = "Reprovado"

# Ordena alunos por média e cria estrutura com aprovados/reprovados
lista_alunos = [{"ID": aluno_id, **dados} for aluno_id, dados in alunos.items()]
lista_ordenada = sorted(lista_alunos, key=lambda x: x["Media"], reverse=True)

resultado = {
    "Aprovados": [a for a in lista_ordenada if a["Status"] == "Aprovado"],
    "Reprovados": [a for a in lista_ordenada if a["Status"] == "Reprovado"]
}

json_string = json.dumps(resultado, ensure_ascii=False, indent=2)

print(json_string)