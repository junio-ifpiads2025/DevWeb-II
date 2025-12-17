import streamlit as st
import json
import os

st.set_page_config(page_title="Enquete de Linguagem", page_icon="💬", layout="centered")

st.title("🗳️ Enquete: Qual sua linguagem de programação favorita?")

# Caminho do arquivo JSON para salvar os votos
FILE_PATH = "votos.json"

# Função para carregar votos do arquivo
def carregar_votos():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as f:
            return json.load(f)
    return {"Python": 0, "JavaScript": 0, "Java/Outro": 0}

# Função para salvar votos no arquivo
def salvar_votos(votos):
    with open(FILE_PATH, "w") as f:
        json.dump(votos, f, indent=4)

# Carrega votos do arquivo
if "votes" not in st.session_state:
    st.session_state.votes = carregar_votos()

# Interface da enquete
options = ["Python", "JavaScript", "Java/Outro"]
choice = st.radio("Escolha uma linguagem:", options)

if st.button("Votar"):
    st.session_state.votes[choice] += 1
    salvar_votos(st.session_state.votes)
    st.success(f"Você votou em: {choice}")

# Mostrar resultados
show_results = st.checkbox("Mostrar resultados da enquete", value=True)

if show_results:
    st.subheader("Resultados:")

    total_votes = sum(st.session_state.votes.values())

    if total_votes == 0:
        st.info("Nenhum voto registrado ainda.")
    else:
        for option, count in st.session_state.votes.items():
            percent = (count / total_votes) * 100
            st.write(f"**{option}**: {count} votos ({percent:.1f}%)")
            st.progress(percent / 100)
