from fastapi.testclient import TestClient
import os

from main import app

client = TestClient(app)

CAD_FILE = "cadastro.txt"


def setup_function():
    # limpa arquivo de cadastro antes de cada teste
    if os.path.exists(CAD_FILE):
        os.remove(CAD_FILE)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json() == "API de Exemplo com FastAPI"


def test_dobro():
    r = client.get("/dobro/3")
    assert r.status_code == 200
    assert r.json()["numero"] == 3
    assert r.json()["dobro"] == 6


def test_produto_desconto():
    payload = {"nome": "Caneta", "preco": 10.0}
    r = client.post("/produto/", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["nome"] == "Caneta"
    assert data["preco_original"] == 10.0
    assert data["preco_com_desconto"] == 9.0


def test_cadastro_escreve_arquivo():
    payload = {"nome": "Lapis", "preco": 2.5}
    r = client.post("/cadastro/", json=payload)
    assert r.status_code == 200
    # checar arquivo
    assert os.path.exists(CAD_FILE)
    with open(CAD_FILE, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
    assert lines[-1] == f"{payload['nome']},{payload['preco']}"
