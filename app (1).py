import streamlit as st
import pandas as pd

# Título do app
st.title("Dashboard de Alocação de Operadores e Máquinas")

# Inicializa os dados se não existirem
if "df" not in st.session_state:
    # Dados iniciais fictícios
    st.session_state.df = pd.DataFrame({
        "Operador": ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"],
        "Função": ["Soldador", "Torneiro", "Montador", "Soldador", "Montador"],
        "Máquina": ["M1", "M2", "M3", "M1", "M2"],
        "Turno": ["Manhã", "Tarde", "Noite", "Manhã", "Tarde"]
    })

# Mostra os dados atuais
st.subheader("📋 Quadro Atual de Operadores")
st.dataframe(st.session_state.df)

# Simulação de movimentação
st.subheader("🔄 Simular Movimentação de Operador")

operadores = st.session_state.df["Operador"].tolist()
maquinas = st.session_state.df["Máquina"].unique().tolist()

operador_selecionado = st.selectbox("Escolha o operador", operadores)
nova_maquina = st.selectbox("Escolha a nova máquina", maquinas)

if st.button("Mover operador"):
    idx = st.session_state.df[st.session_state.df["Operador"] == operador_selecionado].index[0]
    st.session_state.df.at[idx, "Máquina"] = nova_maquina
    st.success(f"{operador_selecionado} movido para a máquina {nova_maquina}")

# Gráfico de distribuição
st.subheader("📊 Distribuição de Operadores por Máquina")
grafico = st.session_state.df["Máquina"].value_counts().reset_index()
grafico.columns = ["Máquina", "Quantidade"]
st.bar_chart(grafico.set_index("Máquina"))

# Exportar dados
st.subheader("📤 Exportar Dados Atualizados")
csv = st.session_state.df.to_csv(index=False).encode("utf-8")
st.download_button("Baixar CSV", csv, "quadro_operadores.csv", "text/csv")
