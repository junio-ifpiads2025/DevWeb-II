"""
Crie uma API com as rotas:

/ → retorna “API de Exemplo com FastAPI”.

/dobro/{numero} → retorna o dobro do número informado.

/produto/ (POST) → recebe nome e preço e retorna o valor com 10% de desconto.

/cadastro/ (POST) cadastrar no arquivo nome do produto e preço 

Fazer com FASTAPI


"""
from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path

app = FastAPI()


class Produto(BaseModel):
	nome: str
	preco: float


@app.get("/")
def raiz():
	return "API de Exemplo com FastAPI"


@app.get("/dobro/{numero}")
def dobro(numero: float):
	return {"numero": numero, "dobro": numero * 2}


@app.post("/produto/")
def produto(produto: Produto):
	"""Aplica 10% de desconto e retorna os valores."""
	preco_desconto = round(produto.preco * 0.9, 2)
	return {
		"nome": produto.nome,
		"preco_original": produto.preco,
		"preco_com_desconto": preco_desconto,
	}


@app.post("/cadastro/")
def cadastro(produto: Produto):
	"""Cadastra o produto em um arquivo local `cadastro.txt` e retorna confirmação."""
	file_path = Path("cadastro.txt")
	# garante que o arquivo exista e adiciona uma linha com nome e preço
	with file_path.open("a", encoding="utf-8") as f:
		f.write(f"{produto.nome},{produto.preco}\n")
	return {"status": "ok", "mensagem": "Produto cadastrado", "produto": produto}
