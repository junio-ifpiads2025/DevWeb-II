"""
Faça um programa que gere uma série de tarefas aleatórias a serem realizadas 
por um usuário ao longo de uma semana. A cada tarefa, o programa verifica o 
tempo que o usuário leva para completá-la e calcula o tempo total gasto ao 
longo da semana, além de gerar um relatório estatístico que inclui a média 
de tempo gasto por tarefa, a maior e a menor duração, utilizando funções dos 
módulos datetime, random e math.
"""
import random
import datetime
import math

# Lista de tarefas possíveis
tarefas_possiveis = [
    "Estudar Python",
    "Fazer exercícios físicos",
    "Ler um livro",
    "Cozinhar",
    "Limpar a casa",
    "Assistir uma aula online",
    "Trabalhar em um projeto",
    "Ir ao mercado",
    "Organizar documentos",
    "Descansar"
]

def gerar_tarefas_semana():
    """Gera uma lista de tarefas para cada dia da semana."""
    dias_semana = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
    tarefas_semana = {}

    for dia in dias_semana:
        # Sorteia de 1 a 3 tarefas por dia
        num_tarefas = random.randint(1, 3)
        tarefas_semana[dia] = random.sample(tarefas_possiveis, num_tarefas)

    return tarefas_semana


def simular_tempo_execucao(tarefas_semana):
    """Simula o tempo gasto em cada tarefa (entre 15 e 180 minutos)."""
    tempos = {}

    for dia, tarefas in tarefas_semana.items():
        tempos[dia] = {}
        for tarefa in tarefas:
            # Gera um tempo aleatório
            tempo_minutos = random.randint(15, 180)
            tempos[dia][tarefa] = tempo_minutos

    return tempos


def gerar_relatorio(tempos):
    """Calcula estatísticas e gera relatório."""
    todos_tempos = [t for dia in tempos.values() for t in dia.values()]
    total = sum(todos_tempos)
    media = total / len(todos_tempos)
    maior = max(todos_tempos)
    menor = min(todos_tempos)

    # Converter total para horas e minutos
    total_horas = math.floor(total / 60)
    total_minutos = total % 60

    print("\n===== RELATÓRIO SEMANAL =====")
    print(f"Data de geração: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Total de tarefas: {len(todos_tempos)}")
    print(f"Tempo total: {total_horas}h {total_minutos}min")
    print(f"Média por tarefa: {media:.2f} minutos")
    print(f"Maior tempo: {maior} minutos")
    print(f"Menor tempo: {menor} minutos\n")

    # Exibir detalhes por dia
    for dia, tarefas in tempos.items():
        print(f"--- {dia} ---")
        for tarefa, tempo in tarefas.items():
            print(f"{tarefa}: {tempo} min")
        print()


# Execução principal
tarefas_semana = gerar_tarefas_semana()
tempos = simular_tempo_execucao(tarefas_semana)
gerar_relatorio(tempos)
