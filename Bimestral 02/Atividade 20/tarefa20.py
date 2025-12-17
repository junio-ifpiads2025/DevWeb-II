"""🧠 Conceitos trabalhados:
Criação de classes e objetos
Uso de listas para armazenamento
Estrutura de menu com loop
Encapsulamento de funcionalidades
Limpeza de tela com o módulo os
Uso de métodos e construtores
🧱 Estrutura do programa:
O programa deve possuir duas classes principais:
Classe Tarefa
Representa uma tarefa individual.
Atributos: titulo e descricao
Método especial __str__() para exibir a tarefa formatada.
Classe GerenciadorTarefas
Gerencia uma lista de tarefas.
Métodos:
adicionar_tarefa(titulo, descricao) → adiciona uma nova tarefa.
listar_tarefas() → exibe todas as tarefas cadastradas.
Além disso, o programa deve conter uma função menu() com as opções:
- Adicionar nova tarefa
- Listar todas as tarefas
- Sair do programa
Cada ação deve limpar a tela automaticamente para manter o terminal organizado (verificar se OS é windows ou linux e executar comando de limpar terminal)
"""

import os

class Tarefa:
    def __init__(self, titulo, descricao):
        self.titulo = titulo
        self.descricao = descricao

    def __str__(self):
        return f"Título: {self.titulo}\nDescrição: {self.descricao}"

class GerenciadorTarefas:
    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, titulo, descricao):
        nova_tarefa = Tarefa(titulo, descricao)
        self.tarefas.append(nova_tarefa)

    def listar_tarefas(self):
        if not self.tarefas:
            print("Nenhuma tarefa cadastrada.")
        else:
            for idx, tarefa in enumerate(self.tarefas, start=1):
                print(f"Tarefa {idx}:\n{tarefa}\n")

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu():
    gerenciador = GerenciadorTarefas()
    while True:
        limpar_tela()
        print("Menu de Tarefas")
        print("1. Adicionar nova tarefa")
        print("2. Listar todas as tarefas")
        print("3. Sair do programa")
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            titulo = input("Digite o título da tarefa: ")
            descricao = input("Digite a descrição da tarefa: ")
            gerenciador.adicionar_tarefa(titulo, descricao)
            input("Tarefa adicionada! Pressione Enter para continuar...")
        elif escolha == '2':
            limpar_tela()
            gerenciador.listar_tarefas()
            input("Pressione Enter para continuar...")
        elif escolha == '3':
            break
        else:
            input("Opção inválida! Pressione Enter para tentar novamente.")

if __name__ == "__main__":
    menu()