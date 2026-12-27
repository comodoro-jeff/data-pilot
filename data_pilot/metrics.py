
import pandas as pd


def filtrar_pedidos_concluidos(df):
    """
    Retorna somente os pedidos concluídos.
    """
    return df[
        df["status"].astype(str).str.strip().str.lower()
        == "concluido"
    ].copy()


def calcular_receita_total(df, categoria=None):
    """
    Calcula a receita total dos pedidos concluídos.

    Permite filtrar por categoria.
    """
    dados = filtrar_pedidos_concluidos(df)

    if categoria is not None:
        dados = dados[
            dados["categoria"].str.lower() == categoria.lower()
        ]

    return float(dados["receita"].sum())


def calcular_total_pedidos(df, categoria=None):
    """
    Calcula a quantidade de pedidos concluídos.
    """
    dados = filtrar_pedidos_concluidos(df)

    if categoria is not None:
        dados = dados[
            dados["categoria"].str.lower() == categoria.lower()
        ]

    return int(dados["pedido_id"].nunique())


def calcular_ticket_medio(df, categoria=None):
    """
    Calcula o ticket médio dos pedidos concluídos.
    """
    receita = calcular_receita_total(df, categoria)
    pedidos = calcular_total_pedidos(df, categoria)

    if pedidos == 0:
        return 0.0

    return receita / pedidos


def calcular_clientes_unicos(df, categoria=None):
    """
    Calcula a quantidade de clientes únicos
    que realizaram pedidos concluídos.
    """
    dados = filtrar_pedidos_concluidos(df)

    if categoria is not None:
        dados = dados[
            dados["categoria"].str.lower() == categoria.lower()
        ]

    return int(dados["cliente_id"].nunique())


def calcular_taxa_cancelamento(df, categoria=None):
    """
    Calcula a porcentagem de pedidos cancelados
    em relação ao total de pedidos.
    """
    dados = df.copy()

    if categoria is not None:
        dados = dados[
            dados["categoria"].str.lower() == categoria.lower()
        ]

    total_pedidos = dados["pedido_id"].nunique()

    if total_pedidos == 0:
        return 0.0

    cancelados = dados[
        dados["status"].str.lower() == "cancelado"
    ]["pedido_id"].nunique()

    return (cancelados / total_pedidos) * 100
