# -*- coding: utf-8 -*-
"""
Created on Tue Jul 29 00:11:34 2025

@author: Édipo
"""

import streamlit as st
import pandas as pd
import plotly.express as px

# Configuração
st.set_page_config(page_title="Perfis na Área de Dados", layout="wide")

# Título
st.title("🔎 Panorama Personalizado do Mercado de Dados - State of Data 2024")

# Carregamento dos dados
@st.cache_data
def carregar_dados():
    return pd.read_csv("df_survey.csv")

df_survey = carregar_dados()

# Menu lateral
st.sidebar.title("🎯 Filtro de Perfil")
cargo = st.sidebar.selectbox(
    "Escolha um cargo:",
    [
        "🔽 Selecione um cargo",
        "Analista de Dados/Data Analyst",
        "Cientista de Dados/Data Scientist",
        "Engenheiro de Dados/Data Engineer/Data Architect"
    ]
)

# Verificar se o cargo foi selecionado
if cargo == "🔽 Selecione um cargo":
    st.warning("Por favor, selecione um cargo para visualizar os dados.")
    st.stop()

# Filtro principal
df_filtrado = df_survey[df_survey["2.f_cargo_atual"] == cargo]

# Linha divisória
st.markdown("---")

st.markdown(
    f"<h3 style='text-align: center;'>📊 Perfil Selecionado: {cargo}</h3>",
    unsafe_allow_html=True
)

# Linha divisória
st.markdown("---")

# Mapeamento dos cargos com prefixos e títulos apropriados
rotinas_config = {
    "Analista de Dados/Data Analyst": {
        "prefix": "7.a.",
        "coluna_base": "7.a_rotina_como_da",
        "titulo": "Tarefas mais comuns entre Analistas de Dados"
    },
    "Cientista de Dados/Data Scientist": {
        "prefix": "8.a.",
        "coluna_base": "8.a_rotina_como_ds",
        "titulo": "Tarefas mais comuns entre Cientistas de Dados"
    },
    "Engenheiro de Dados/Data Engineer/Data Architect": {
        "prefix": "6.a.",
        "coluna_base": "6.a_rotina_como_de",
        "titulo": "Tarefas mais comuns entre Engenheiros de Dados"
    }
}

# Recupera a configuração do cargo selecionado
config = rotinas_config.get(cargo)

if config:
    col_prefixo = config["prefix"]
    coluna_base = config["coluna_base"]
    titulo = config["titulo"]

    # Filtra colunas e dados (5 mais comuns)
    colunas_rotina = [col for col in df_survey.columns if col.startswith(col_prefixo)]
    df_rotina = df_survey[df_survey[coluna_base].notna()]
    dados_rotina = df_rotina[colunas_rotina].sum().sort_values(ascending=False).head(5)

    # Prepara DataFrame para visualização
    df_plot_rotina = dados_rotina.reset_index()
    df_plot_rotina.columns = ["Tarefa", "Quantidade"]

    # Cria o gráfico
    fig_rotina = px.bar(
        df_plot_rotina,
        x="Quantidade",
        y="Tarefa",
        orientation="h",
        title=titulo,
        text="Quantidade",
        color_discrete_sequence=px.colors.qualitative.Dark24
    )
    fig_rotina.update_layout(yaxis=dict(autorange="reversed"))

    # Exibe no topo
    st.plotly_chart(fig_rotina, use_container_width=True)


# Gráfico 1 - Distribuição por Faixa Etária

# Linha divisória
st.markdown("---")

# --- Gráfico de Faixa Etária ---
faixa_etaria = df_filtrado["1.a.1_faixa_idade"].value_counts().sort_index().reset_index()
faixa_etaria.columns = ["Faixa Etária", "Número de Profissionais"]

# col1, col2 = st.columns(2)
col1, col2, col3 = st.columns([1, 0.02, 1])  # A segunda "coluna" será a linha na vertical

with col1:
    st.subheader("📊 Faixa Etária")
    fig_faixa = px.bar(
        faixa_etaria,
        x="Faixa Etária",
        y="Número de Profissionais",
        title="Distribuição por Faixa Etária",
        text="Número de Profissionais",
        color_discrete_sequence=px.colors.qualitative.Plotly

    )
    st.plotly_chart(fig_faixa, use_container_width=True)

# Coluna criada para separar os gráficos
with col2:
    st.markdown(
        """<div style='height: 500px; border-left: 2px dashed #888; margin: auto;'></div>""",
        unsafe_allow_html=True
    )

    
# --- Gráfico de Gênero (Treemap) ---
dados_genero = df_filtrado["1.b_genero"].value_counts().reset_index()
dados_genero.columns = ["Gênero", "Quantidade"]

with col3:
    st.subheader("👥 Gênero")
    fig_genero = px.treemap(
        dados_genero,
        path=["Gênero"],
        values="Quantidade",
        title="Distribuição por Gênero"
    )
    st.plotly_chart(fig_genero, use_container_width=True)

# Linha divisória
st.markdown("---")

with st.container():
    
    st.markdown(
        f"<h3 style='text-align: center;'>### 🌎 Diversidade e Inclusão no Mercado de Dados ### </h3>",
        unsafe_allow_html=True
    )
    ##st.markdown("### 🌎 Diversidade e Inclusão no Mercado de Dados")

    col1, col2, col3 = st.columns([1, 0.02, 1])

    with col1:
        st.subheader("🎨 Cor / Raça / Etnia")
        cor_raca = df_filtrado["1.c_cor/raca/etnia"].value_counts().sort_index().reset_index()
        cor_raca.columns = ["Cor / Raça / Etnia", "Número de Profissionais"]
        fig_cor = px.bar(
            cor_raca,
            x="Cor / Raça / Etnia",
            y="Número de Profissionais",
            title="Distribuição por Cor / Raça / Etnia",
            text="Número de Profissionais"
        )
        fig_cor.update_layout(
            xaxis_title="Cor / Raça / Etnia",
            yaxis_title="Número de Profissionais"
        )
        st.plotly_chart(fig_cor, use_container_width=True)
        
        
    # Coluna criada para separar os gráficos
    with col2:
        st.markdown(
            """<div style='height: 500px; border-left: 2px dashed #888; margin: auto;'></div>""",
            unsafe_allow_html=True
        )


    with col3:
        st.subheader("♿ Profissionais que se Declaram PCD")
        dados_pcd = df_filtrado["1.d_pcd"].value_counts().reset_index()
        dados_pcd.columns = ["Declaração PCD", "Quantidade"]
        fig_pcd = px.bar(
            dados_pcd,
            x="Quantidade",
            y="Declaração PCD",
            orientation="h",
            text="Quantidade",
            title="Proporção de Profissionais que se Declaram PCD"
        )
        fig_pcd.update_layout(
            yaxis_title="Resposta",
            xaxis_title="Número de Profissionais"
        )
        st.plotly_chart(fig_pcd, use_container_width=True)

# Linha divisória
st.markdown("---")

st.subheader("💡 Percepções sobre Impacto na Carreira")
impactos = df_filtrado[[
    '1.e.1_Não acredito que minha experiência profissional seja afetada',
    '1.e.2_Sim, devido a minha Cor/Raça/Etnia',
    '1.e.3_Sim, devido a minha identidade de gênero',
    '1.e.4_Sim, devido ao fato de ser PCD'
]].sum().sort_values(ascending=True)

df_impactos = impactos.reset_index()
df_impactos.columns = ["Tipo de Impacto", "Número de Profissionais"]

fig_impacto = px.bar(
    df_impactos,
    x="Número de Profissionais",
    y="Tipo de Impacto",
    orientation="h",
    title="Percepções de Impacto na Carreira",
    text="Número de Profissionais"
)
st.plotly_chart(fig_impacto, use_container_width=True)

# Linha divisória
st.markdown("---")

# Espaço para futuros gráficos ou insights adicionais

st.markdown("#### ✨ Em breve: comparações com médias nacionais ou benchmark por setor.")
