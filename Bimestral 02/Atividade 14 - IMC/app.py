import streamlit as st

st.set_page_config(page_title="Calculadora de Saúde Inteligente", page_icon="🏥", layout="wide")

st.title("🏥 Calculadora de Saúde Inteligente")
st.write("Analise seu estado físico e receba recomendações automáticas de saúde.")

col1, col2, col3 = st.columns(3)

# Entradas do usuário
with col1:
    idade = st.number_input("Idade (anos)", min_value=10, max_value=100, value=25)
    sexo = st.selectbox("Sexo", ["Masculino", "Feminino"])
with col2:
    peso = st.number_input("Peso (kg)", min_value=30.0, max_value=200.0, value=70.0, step=0.1)
    altura = st.number_input("Altura (cm)", min_value=120.0, max_value=220.0, value=170.0, step=0.1)
with col3:
    nivel = st.selectbox("Nível de atividade", ["Sedentário", "Leve", "Moderado", "Ativo", "Muito ativo"])

st.header("📊 Resultados")
infoCol1, infoCol2 = st.columns(2)

with infoCol1:   
    # Cálculo do IMC
    altura_m = altura / 100
    imc = peso / (altura_m ** 2)
    

    # Cálculo da TMB
    if sexo == "Masculino":
        tmb = 88.36 + (13.4 * peso) + (4.8 * altura) - (5.7 * idade)
    else:
        tmb = 447.6 + (9.2 * peso) + (3.1 * altura) - (4.3 * idade)

    # Fator atividade
    fatores = {
        "Sedentário": 1.2,
        "Leve": 1.375,
        "Moderado": 1.55,
        "Ativo": 1.725,
        "Muito ativo": 1.9,
    }
    gasto_calorico = tmb * fatores[nivel]

    # Exibição dos resultados

    if imc < 18.5:
        imc_status = "Abaixo do peso"
        cor = "off"
    elif 18.5 <= imc < 25:
        imc_status = "Peso normal"
        cor = "normal"
    elif 25 <= imc < 30:
        imc_status = "Sobrepeso"
        cor = "inverse"
    else:
        imc_status = "Obesidade"
        cor = "inverse"

    st.metric(label="IMC", value="24.22", delta=imc_status, delta_color=cor)
    st.metric(label="TMB kcal/dia", value=f"{tmb:.0f}")
    st.metric(label="Gasto Calórico Diário", value=f"{gasto_calorico:.0f}")

with infoCol2:
    # Recomendação automática
    if imc < 18.5:
        st.info("🍽️ Aumente a ingestão calórica e procure acompanhamento nutricional.")
    elif imc < 25:
        st.success("✅ Mantenha uma dieta equilibrada e continue com atividade física.")
    elif imc < 30:
        st.warning("⚠️ Pratique exercícios regulares e ajuste sua alimentação.")
    else:
        st.error("🚨 Consulte um profissional de saúde para orientações específicas.")