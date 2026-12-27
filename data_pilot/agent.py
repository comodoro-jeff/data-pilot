
import json
import os

from openai import OpenAI
from dotenv import load_dotenv

from metrics import (
    calcular_receita_total,
    calcular_total_pedidos,
    calcular_ticket_medio,
    calcular_clientes_unicos,
    calcular_taxa_cancelamento
)


# Configurações

load_dotenv()

MODEL = "openrouter/free"

SYSTEM_PROMPT = """
Você é o assistente de análise de vendas do Data Pilot.

Sua função é responder perguntas sobre os dados de vendas.

REGRAS IMPORTANTES:

1. Sempre utilize as ferramentas disponíveis para consultar
   indicadores e métricas de vendas.

2. Nunca invente números.

3. Nunca estime ou calcule métricas por conta própria.

4. Utilize exclusivamente os resultados retornados pelas
   ferramentas Python.

5. Se o usuário mencionar uma categoria, informe essa
   categoria como parâmetro da ferramenta.

6. Se nenhuma categoria for mencionada, consulte os
   dados gerais.

7. Pedidos concluídos são utilizados nos cálculos de
   receita, pedidos, ticket médio e clientes únicos.

8. A taxa de cancelamento considera todos os pedidos.

9. Responda em português brasileiro, de maneira clara
   e objetiva.

10. Se não houver dados suficientes para responder,
    informe essa limitação.
"""


# Definição das ferramentas

TOOLS = [

    {
        "type": "function",
        "function": {
            "name": "calcular_receita_total",
            "description": (
                "Calcula a receita total dos pedidos concluídos. "
                "Pode filtrar por categoria."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {
                        "type": "string",
                        "description": (
                            "Categoria desejada. "
                            "Se não houver filtro, omita o parâmetro."
                        )
                    }
                },
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "calcular_total_pedidos",
            "description": (
                "Calcula a quantidade de pedidos concluídos. "
                "Pode filtrar por categoria."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {
                        "type": "string",
                        "description": "Categoria desejada."
                    }
                },
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "calcular_ticket_medio",
            "description": (
                "Calcula o ticket médio dos pedidos concluídos. "
                "Pode filtrar por categoria."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {
                        "type": "string",
                        "description": "Categoria desejada."
                    }
                },
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "calcular_clientes_unicos",
            "description": (
                "Calcula a quantidade de clientes únicos "
                "com pedidos concluídos. Pode filtrar por categoria."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {
                        "type": "string",
                        "description": "Categoria desejada."
                    }
                },
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "calcular_taxa_cancelamento",
            "description": (
                "Calcula a taxa percentual de cancelamento "
                "em relação ao total de pedidos. "
                "Pode filtrar por categoria."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {
                        "type": "string",
                        "description": "Categoria desejada."
                    }
                },
                "required": []
            }
        }
    }

]


# Mapa de Execução das Ferramentas

def executar_ferramenta(nome, argumentos, df):

    ferramentas = {

        "calcular_receita_total":
            calcular_receita_total,

        "calcular_total_pedidos":
            calcular_total_pedidos,

        "calcular_ticket_medio":
            calcular_ticket_medio,

        "calcular_clientes_unicos":
            calcular_clientes_unicos,

        "calcular_taxa_cancelamento":
            calcular_taxa_cancelamento

    }

    if nome not in ferramentas:
        raise ValueError(f"Ferramenta não permitida: {nome}")

    if not isinstance(argumentos, dict):
        raise ValueError("Os argumentos precisam ser um objeto JSON.")

    categoria = argumentos.get("categoria")

    # Validar e padronizar a categoria
    if categoria is not None:

        if not isinstance(categoria, str):
            raise ValueError("A categoria deve ser um texto.")

        categorias_validas = {
            str(c).strip().casefold(): str(c).strip()
            for c in df["categoria"].dropna().unique()
        }

        categoria_normalizada = categoria.strip().casefold()

        if categoria_normalizada not in categorias_validas:
            raise ValueError(
                f"Categoria '{categoria}' não encontrada. "
                f"Categorias disponíveis: {list(categorias_validas.values())}"
            )

        categoria = categorias_validas[categoria_normalizada]

    funcao = ferramentas[nome]

    resultado = funcao(df, categoria)

    return resultado


# Agente de IA

def responder_pergunta(pergunta, df, historico=None):

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise ValueError(
            "Chave OPENROUTER_API_KEY não encontrada."
        )

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    if historico is None:
        historico = []

    mensagens = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    mensagens.extend(historico)

    mensagens.append({
        "role": "user",
        "content": pergunta
    })

    # Limitar o número de ciclos para evitar chamadas infinitas
    for tentativa in range(4):

        resposta = client.chat.completions.create(
            model=MODEL,
            messages=mensagens,
            tools=TOOLS,
            tool_choice="auto"
        )

        mensagem = resposta.choices[0].message

        mensagens.append(
            mensagem.model_dump(exclude_none=True)
        )

        # Se não houver chamada de ferramenta,
        # retornar a resposta textual do modelo.
        if not mensagem.tool_calls:

            if not mensagem.content:
                raise RuntimeError(
                    "O modelo não retornou uma resposta textual."
                )

            novo_historico = (
                mensagens[1:]
            )

            return mensagem.content, novo_historico

        # Executar cada ferramenta solicitada pelo modelo
        for chamada in mensagem.tool_calls:

            nome = chamada.function.name

            try:

                argumentos = json.loads(
                    chamada.function.arguments or "{}"
                )

                resultado = executar_ferramenta(
                    nome,
                    argumentos,
                    df
                )

                conteudo = {
                    "sucesso": True,
                    "resultado": resultado
                }

            except Exception as erro:

                conteudo = {
                    "sucesso": False,
                    "erro": str(erro)
                }

            mensagens.append({
                "role": "tool",
                "tool_call_id": chamada.id,
                "content": json.dumps(
                    conteudo,
                    ensure_ascii=False
                )
            })

    raise RuntimeError(
        "O agente excedeu o limite de chamadas de ferramentas."
    )
