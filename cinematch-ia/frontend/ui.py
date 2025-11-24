import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="CineMatch AI", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
    <style>
        .main { background-color: #f8f9fa; }
        h1 { color: #2c3e50; font-family: 'Helvetica Neue', sans-serif; font-weight: 700; }
        
        /* Cartões de Métricas */
        div[data-testid="metric-container"] {
            background-color: #ffffff;
            border: 1px solid #e0e0e0;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }
        
        /* Botão */
        .stButton button {
            background-color: #2c3e50;
            color: white;
            border-radius: 8px;
            font-weight: 600;
            width: 100%;
        }
        .stButton button:hover { background-color: #34495e; color: white; }
    </style>
""", unsafe_allow_html=True)

API_URL = "http://127.0.0.1:8000"

@st.cache_data
def load_data():
    try:
        users = requests.get(f"{API_URL}/usuarios").json()
        itens = requests.get(f"{API_URL}/itens").json()
        return users, pd.DataFrame(itens)
    except:
        return [], pd.DataFrame()

usuarios_lista, df_itens = load_data()

st.title("🍿 CineMatch AI")
st.markdown("##### Sistema de Recomendação Baseado em Conteúdo")
st.markdown("---")

with st.sidebar:
    st.header("Painel de Controle")
    modo = st.radio("Modo:", ["🎬 Perfil Existente", "✨ Criar Gosto Manual"])
    
    payload = {}
    
    if modo == "🎬 Perfil Existente":
        usuario_selecionado = st.selectbox("Usuário:", usuarios_lista)
        if usuario_selecionado:
            payload["usuario_id"] = usuario_selecionado
            
            with st.expander("📜 Ver Histórico"):
                try:
                    hist = requests.get(f"{API_URL}/historico/{usuario_selecionado}").json()
                    if hist:
                        df_hist = pd.DataFrame(hist)
                        def style_hist(val):
                            color = '#d4edda' if "Gostou" in val else '#f8d7da'
                            return f'background-color: {color}; color: black'
                        st.dataframe(df_hist[["Filme", "Avaliação"]].style.map(style_hist, subset=['Avaliação']), 
                                     use_container_width=True, hide_index=True)
                except: pass
    else:
        filmes_nomes = df_itens["nome"].tolist() if not df_itens.empty else []
        selecionados = st.multiselect("Filmes Favoritos:", filmes_nomes)
        if selecionados:
            ids = df_itens[df_itens["nome"].isin(selecionados)]["item_id"].tolist()
            payload["perfil_manual"] = ids

    st.divider()
    top_k = st.slider("Quantidade:", 1, 15, 5)
    payload["top_k"] = top_k
    
    st.markdown("###")
    btn_processar = st.button("🚀 PROCESSAR")

if btn_processar:
    if not payload:
        st.warning("Selecione um usuário ou filmes primeiro.")
    else:
        with st.spinner("Analisando..."):
            try:
                response = requests.post(f"{API_URL}/recomendar", json=payload)
                data = response.json()
                recs = data["recomendacoes"]
                metrics = data["metricas"]

                if "precision" in metrics:
                    st.markdown("### 📊 Validação")
                    cols = st.columns(4)
                    cols[0].metric("Precisão", f"{metrics['precision']:.2f}")
                    cols[1].metric("Recall", f"{metrics['recall']:.2f}")
                    cols[2].metric("F1-Score", f"{metrics['f1_score']:.2f}")
                    with cols[3]:
                        st.info("**Base de Teste:**\nFilmes Ocultos")
                    st.divider()

                if recs:
                    st.subheader(f"Sugestões ({len(recs)})")
                    df_view = pd.DataFrame(recs)
                    
                    df_view["Relevante"] = df_view["eh_relevante"]
                    
                    cols_show = ["nome", "generos", "descricao", "Relevante"]
                    
                    def highlight_row(row):
                        if row["Relevante"]:
                            return ['background-color: #50aa40'] * len(row)
                        return [''] * len(row)
                    table_height = (len(df_view) * 35) + 38

                    st.dataframe(
                        df_view[cols_show].style.apply(highlight_row, axis=1),
                        use_container_width=True,
                        hide_index=True,
                        height=table_height,
                        column_config={
                            "nome": st.column_config.TextColumn("Título", width="medium"),
                            "generos": "Gênero",
                            "descricao": st.column_config.TextColumn("Sinopse", width="large"),
                            "Relevante": st.column_config.CheckboxColumn(
                                "Acerto?",
                                help="Marcado se o modelo acertou um filme do teste oculto",
                                disabled=True 
                            )
                        }
                    )
                    
                    if df_view["Relevante"].any():
                        st.success("✅ Linhas verdes e caixas marcadas indicam acertos na base de teste (Gabarito).")
                else:
                    st.warning("Sem recomendações.")

            except Exception as e:
                st.error(f"Erro: {e}")

elif df_itens.empty:
    st.error("Backend Offline.")
else:
    st.markdown("<div style='text-align: center; padding: 50px; color: #bdc3c7;'><h3>👈 Configure e clique em Processar</h3></div>", unsafe_allow_html=True)