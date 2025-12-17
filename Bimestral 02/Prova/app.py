import random
import streamlit as st

# Array de palavras principais
palavras_principais = ["MUSICA", "AMIZADE", "FELICIDADE", "AVENTURA", "NATUREZA","CULTURA", "ESPORTES", "TECNOLOGIA", "VIAGEM", "SAUDE"];

st.set_page_config(page_title="Jogo de Palavras", page_icon="🧩", layout="wide")
# Cabeçalho
st.markdown("<h1 style='text-align:center; color:#6f6cf6; font-weight:bold'>🧠 Jogo de Palavras</h1> ", unsafe_allow_html=True)
st.markdown("<div style='text-align:center; font-size:15px;'>Para cada letra da palavra, pense em uma palavra que comece com ela!</div>", unsafe_allow_html=True)

st.divider()
# Inicialização do estado da sessão
if "palavra" not in st.session_state:
    st.session_state.palavra = random.choice(palavras_principais);
    st.session_state.index = 0
    st.session_state.pontuacao = 0
    st.session_state.respostas = []
    st.session_state.acertos = 0

palavra = st.session_state.palavra
index = st.session_state.index
pontuacao = st.session_state.pontuacao
acertos = st.session_state.acertos

# Função para reiniciar o jogo
def reiniciar_jogo():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()

# Colunas para mostrar a palavra e o botão de atualizar
palCol1,palCol2 = st.columns(2)
with palCol1:
    st.markdown(f"**Palavra:** <span style='color:#6f6cf6; font-size:20px; font-weight:bold'>{palavra}</span>", unsafe_allow_html=True)
with palCol2:
    if st.button("🔁 Atualizar"):
        reiniciar_jogo()

st.markdown(f"**Pontuação:** <span style='color:blue; font-size:20px; font-weight:bold'>{pontuacao}</span>", unsafe_allow_html=True)

# Colunas para mostrar o progresso e os acertos
col1, col2 = st.columns(2);
with col1:
    st.write("Progresso:")
with col2:
    st.write(f"**Acertos:** {acertos}/{len(palavra)}")
st.progress(index / len(palavra))

cols = st.columns(len(palavra))
# Mostra as letras da palavra 
for i, letra in enumerate(palavra):
    with cols[i]:
        if i < index:
            st.markdown(f"<div style='text-align:center; padding:10px; background:#22c55e; border-radius:8px;'><h3 style='color:#ffffff; margin:0;'>{letra}</h3></div>", unsafe_allow_html=True)
        elif i == index:
            st.markdown(f"<div style='text-align:center; padding:10px; background:#6f6cf6; border-radius:8px;'><h3 style='color:#ffffff; margin:0;'>{letra}</h3></div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='text-align:center; padding:10px; background:#e5e7eb; border-radius:8px;'><h3 style='color:#6c757d; margin:0;'>{letra}</h3></div>", unsafe_allow_html=True)

st.divider()

# Função para verificar a resposta do usuário
def verificar_resposta(letra_atual, resposta):
    if resposta.strip() and resposta[0].upper() == letra_atual:
        return True
    else:
        return False

# Jogo em andamento
if index < len(palavra):
    letra_atual = palavra[index]
    st.markdown(f"<div style='text-align:center; padding:15px; background:#6f6cf6; border-radius:8px; margin:10px auto; width:100px; font-size:2em; font-weight:bold; color:#ffffff;'>{letra_atual}</div>", unsafe_allow_html=True)
    st.markdown(f"<h3 style='text-align:center;'>Pense em uma palavra com '{letra_atual}'</h3>", unsafe_allow_html=True)


    
    resposta = st.text_input(f"Digite uma palavra que comece com '{letra_atual}'", key=f"input_{index}")

    if st.button("Enviar", key=f"botao_{index}"):
        if verificar_resposta(letra_atual, resposta):
            st.session_state.pontuacao += 20
            st.session_state.respostas.append((letra_atual, resposta, True))
            st.session_state.acertos += 1
        else:
            st.session_state.respostas.append((letra_atual, resposta, False))
        st.session_state.index += 1
        st.rerun()

# Fim do jogo
else:
    st.success("Fim do jogo!")
    acertos = sum(1 for _, _, certo in st.session_state.respostas if certo)

    st.write(f"**Palavra principal:** {st.session_state.palavra}")
    st.write(f"**Respostas corretas:** {acertos}/{len(palavra)}")
    st.write(f"**Pontuação final:** {pontuacao}")

    if acertos == len(palavra):
        st.success("Parabéns! Você ganhou o jogo!")
    elif acertos >= len(palavra) // 2:
        st.info("Quase!")
    else:
        st.warning("Perdeu! Tente novamente!")
    st.info("Parabéns! Continue treinando seu vocabulário!")
    if st.button("🔁 Jogar novamente"):
        reiniciar_jogo()

# Rodapé
st.write("Exercite sua mente e ganhe pontos!")