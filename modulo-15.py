import streamlit as st
import pandas as pd
import numpy as np
import time

# ======================================
# TÍTULO E INTRODUÇÃO
# ======================================

st.title("📊 Aplicativo de Demonstração — EBAC + Streamlit")
st.header("Explorando 20+ funcionalidades do Streamlit")
st.subheader("Um exemplo prático com textos, gráficos, tabelas e interatividade")

st.markdown("""
Este aplicativo demonstra várias funções da biblioteca **Streamlit**, conforme os tutoriais oficiais.  
Você pode rolar para baixo e testar cada componente interativo 👇
""")

st.divider()

# ======================================
# TEXTO E FORMATAÇÃO
# ======================================

st.markdown("### 📝 Exibição de texto e markdown")
st.text("Este é um texto simples.")
st.write("E este é um texto com o comando `st.write()`.")
st.markdown("**Texto em negrito** e _itálico_ usando Markdown.")

st.code("st.write('Olá, Streamlit!')", language="python")

st.divider()

# ======================================
# ENTRADAS DO USUÁRIO
# ======================================

st.markdown("### 🎛️ Entradas interativas")

nome = st.text_input("Digite seu nome:")
idade = st.number_input("Informe sua idade:", min_value=0, max_value=120)
aceito = st.checkbox("Aceito os termos e condições")

if aceito:
    st.success(f"Obrigado, {nome}! Sua idade é {idade} anos.")

st.divider()

# ======================================
# SLIDER, SELECTBOX E RADIO BUTTON
# ======================================

st.markdown("### 🔘 Widgets de seleção")

nota = st.slider("Escolha uma nota (0 a 10):", 0, 10, 7)
linguagem = st.selectbox("Escolha sua linguagem favorita:", ["Python", "R", "SQL", "JavaScript"])
genero = st.radio("Selecione seu gênero:", ["Masculino", "Feminino", "Prefiro não dizer"])

st.write(f"✅ Linguagem escolhida: **{linguagem}** | Nota: **{nota}**")

st.divider()

# ======================================
# UPLOAD DE ARQUIVO
# ======================================

st.markdown("### 📂 Upload de arquivos")

arquivo = st.file_uploader("Envie um arquivo CSV", type=["csv"])
if arquivo is not None:
    df = pd.read_csv(arquivo)
    st.write("Visualização dos dados:")
    st.dataframe(df.head())

st.divider()

# ======================================
# GRÁFICOS AUTOMÁTICOS
# ======================================

st.markdown("### 📈 Gráficos simples com dados aleatórios")

dados = pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])
st.line_chart(dados)
st.bar_chart(dados)
st.area_chart(dados)

st.divider()

# ======================================
# LAYOUT — COLUNAS E SIDEBAR
# ======================================

st.markdown("### 🧱 Layout: colunas e barra lateral")

col1, col2 = st.columns(2)
col1.write("👉 Esta é a coluna 1")
col2.write("👉 Esta é a coluna 2")

st.sidebar.header("Menu lateral")
st.sidebar.write("Use esta barra lateral para configurações adicionais")
st.sidebar.slider("Volume", 0, 100, 50)

st.divider()

# ======================================
# PROGRESS BAR E STATUS
# ======================================

st.markdown("### ⏳ Barra de progresso e animações")

progresso = st.progress(0)
for i in range(100):
    time.sleep(0.01)
    progresso.progress(i + 1)
st.success("Carregamento completo!")

st.divider()

# ======================================
# CACHE DE DADOS
# ======================================

st.markdown("### 💾 Uso de cache para otimização")

@st.cache_data
def carregar_dados():
    time.sleep(2)
    return pd.DataFrame(np.random.randn(100, 3), columns=["X", "Y", "Z"])

st.write("Carregando dados com cache...")
dados_cache = carregar_dados()
st.write(dados_cache.head())

st.divider()

# ======================================
# SESSION STATE
# ======================================

st.markdown("### 🧠 Estado de sessão (Session State)")

if "contador" not in st.session_state:
    st.session_state.contador = 0

if st.button("Clique para somar +1"):
    st.session_state.contador += 1

st.write(f"Contador atual: {st.session_state.contador}")

st.divider()

# ======================================
# MULTIPÁGINAS / TABS
# ======================================

st.markdown("### 📑 Abas (Tabs)")

tab1, tab2, tab3 = st.tabs(["📈 Dados", "🗺️ Mapa", "💬 Mensagem"])

with tab1:
    st.write("Aqui estão alguns dados de exemplo:")
    st.dataframe(dados.head())

with tab2:
    st.map(pd.DataFrame({
        'lat': [-23.5505, -22.9035, -25.4284],
        'lon': [-46.6333, -43.2096, -49.2733]
    }))

with tab3:
    st.write("Envie uma mensagem abaixo:")
    msg = st.text_area("Digite aqui:")
    if st.button("Enviar"):
        st.success("Mensagem enviada com sucesso!")

st.divider()

# ======================================
# IMAGEM, ÁUDIO E VÍDEO
# ======================================

st.markdown("### 🖼️ Mídia")

st.image("https://static.streamlit.io/examples/dice.jpg", caption="Exemplo de imagem")
st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
st.video("https://www.youtube.com/watch?v=B2iAodr0fOo")

st.divider()

# ======================================
# DOWNLOAD DE ARQUIVOS
# ======================================

st.markdown("### 📥 Download de arquivos")

csv = dados.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Baixar CSV de exemplo",
    data=csv,
    file_name="dados_exemplo.csv",
    mime="text/csv"
)

st.divider()

# ======================================
# FINAL
# ======================================

st.success("✅ Fim da demonstração! Você testou mais de 20 recursos do Streamlit 🎉")
st.balloons()
