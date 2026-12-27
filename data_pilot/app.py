
import streamlit as st
import pandas as pd
import plotly.express as px

from metrics import (
    calcular_receita_total,
    calcular_total_pedidos,
    calcular_ticket_medio,
    calcular_clientes_unicos,
    calcular_taxa_cancelamento
)

from agent import responder_pergunta


# Configurações da página

st.set_page_config(
    page_title="Data Pilot",
    page_icon="🚀",
    layout="wide"
)


# Formatação

def formatar_moeda(valor):

    valor_formatado = f"{valor:,.2f}"

    valor_formatado = (
        valor_formatado
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    return f"R$ {valor_formatado}"


# Carregamento de Dados

@st.cache_data
def carregar_dados():

    df = pd.read_csv(
        "sales_clean.csv",
        sep=";",
        decimal=",",
        parse_dates=["data"]
    )

    return df


df = carregar_dados()


# Estado da Conversa

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []

if "agent_history" not in st.session_state:
    st.session_state.agent_history = []


# Menu Lateral

st.sidebar.title("🚀 Data Pilot")

st.sidebar.markdown(
    "Painel inteligente de análise de vendas"
)

pagina = st.sidebar.radio(
    "Navegação",
    ["Dashboard", "Chat"]
)

st.sidebar.divider()

st.sidebar.caption(
    "Data Pilot | Análise de dados com IA"
)


# Dashboard

if pagina == "Dashboard":

    st.title("📊 Dashboard de Vendas")

    st.markdown(
        "Acompanhe os principais indicadores comerciais."
    )

    # Filtro de Categoria

    categorias = ["Todas"] + sorted(
        df["categoria"].dropna().unique().tolist()
    )

    categoria_selecionada = st.selectbox(
        "Selecione uma categoria:",
        categorias
    )

    categoria = (
        None
        if categoria_selecionada == "Todas"
        else categoria_selecionada
    )

    # Métricas

    receita = calcular_receita_total(
        df, categoria
    )

    pedidos = calcular_total_pedidos(
        df, categoria
    )

    ticket = calcular_ticket_medio(
        df, categoria
    )

    clientes = calcular_clientes_unicos(
        df, categoria
    )

    cancelamento = calcular_taxa_cancelamento(
        df, categoria
    )

    # Cards

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Receita Total",
        formatar_moeda(receita)
    )

    col2.metric(
        "Pedidos Concluídos",
        f"{pedidos:,}".replace(",", ".")
    )

    col3.metric(
        "Ticket Médio",
        formatar_moeda(ticket)
    )

    col4.metric(
        "Clientes Únicos",
        f"{clientes:,}".replace(",", ".")
    )

    st.divider()

    st.metric(
        "Taxa de Cancelamento",
        f"{cancelamento:.2f}%".replace(".", ",")
    )

    # Gráfico Mensal

    st.subheader("Receita por mês")

    dados_grafico = df[
        df["status"].str.lower() == "concluido"
    ].copy()

    if categoria is not None:

        dados_grafico = dados_grafico[
            dados_grafico["categoria"] == categoria
        ]

    dados_grafico["mes"] = (
        dados_grafico["data"]
        .dt.to_period("M")
        .astype(str)
    )

    receita_mensal = (
        dados_grafico
        .groupby("mes", as_index=False)["receita"]
        .sum()
        .sort_values("mes")
    )

    fig = px.bar(
        receita_mensal,
        x="mes",
        y="receita",
        title="Receita mensal",
        labels={
            "mes": "Mês",
            "receita": "Receita (R$)"
        },
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Mês",
        yaxis_title="Receita (R$)",
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Tabela

    st.subheader("Dados de vendas")

    dados_tabela = df.copy()

    if categoria is not None:

        dados_tabela = dados_tabela[
            dados_tabela["categoria"] == categoria
        ]

    st.dataframe(
        dados_tabela,
        use_container_width=True,
        hide_index=True
    )


# Chat com IA

elif pagina == "Chat":

    st.title("🤖 Data Pilot AI")

    st.markdown(
        """
        Converse com os dados da sua loja!

        Faça perguntas sobre receita, pedidos,
        clientes, ticket médio e cancelamentos.
        """
    )

    st.caption(
        "O assistente consulta as funções Python "
        "para obter os indicadores."
    )

    # Botão para Limpas Conversa

    if st.button("🗑️ Limpar conversa"):

        st.session_state.chat_messages = []
        st.session_state.agent_history = []

        st.rerun()

    st.divider()

    # Exibir histórico 

    for mensagem in st.session_state.chat_messages:

        with st.chat_message(mensagem["role"]):

            st.markdown(mensagem["content"])

    # Entrada do usuário

    pergunta = st.chat_input(
        "Pergunte algo sobre suas vendas..."
    )

    if pergunta:

        # Exibir pergunta
        st.session_state.chat_messages.append({
            "role": "user",
            "content": pergunta
        })

        with st.chat_message("user"):
            st.markdown(pergunta)

        # Consultar agente
        with st.chat_message("assistant"):

            with st.spinner(
                "Analisando os dados..."
            ):

                try:

                    resposta, novo_historico = (
                        responder_pergunta(
                            pergunta,
                            df,
                            st.session_state.agent_history
                        )
                    )

                    st.session_state.agent_history = (
                        novo_historico
                    )

                    st.markdown(resposta)

                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "content": resposta
                    })

                except Exception as erro:

                    mensagem_erro = (
                        "Não foi possível processar sua pergunta. "
                        "Verifique a conexão com o OpenRouter "
                        "e tente novamente."
                    )

                    st.error(mensagem_erro)

                    st.caption(
                        f"Detalhes técnicos: {str(erro)}"
                    )

                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "content": mensagem_erro
                    })
