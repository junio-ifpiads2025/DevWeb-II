import json

'''
Exercício 2**: Usando JSON, crie um arquivo `inventario.json` que armazene produtos e quantidades de uma loja.
Crie funções para adicionar um produto, remover um produto e listar todos os produtos. 3. 

'''

ARQUIVO = "inventario.json"

def carregar_inventario():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError as e:
        raise e
       

def salvar_inventario(inventario):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(inventario, f, indent=4, ensure_ascii=False)

def adicionar_produto(nome, quantidade):
    inventario = carregar_inventario()
    inventario["produtos"].append({"nome": nome, "quantidade": quantidade})
    salvar_inventario(inventario)

def remover_produto(nome):
    inventario = carregar_inventario()
    inventario["produtos"] = [
        p for p in inventario["produtos"] if p["nome"] != nome
    ]
    salvar_inventario(inventario)

def listar_produtos():
    inventario = carregar_inventario()
    if not inventario["produtos"]:
        print("📦 Inventário vazio!")
    else:
        print("\n--- Produtos no inventário ---")
        for p in inventario["produtos"]:
            print(f"{p['nome']} - {p['quantidade']} unidades")

adicionar_produto("Arroz", 10)
adicionar_produto("Feijão", 5)
listar_produtos()
remover_produto("Arroz")
listar_produtos()
