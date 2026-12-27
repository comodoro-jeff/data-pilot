# Data Pilot — Dashboard de Vendas com Inteligência Artificial

**Data Analytics • Business Intelligence • Data Visualization • IA Generativa • Python**

Projeto desenvolvido como parte de um desafio prático de análise de dados e Inteligência Artificial, com o objetivo de transformar uma base de vendas em uma solução interativa de Business Intelligence, integrada a um agente de IA capaz de responder perguntas sobre os dados em linguagem natural.

A solução combina uma dashboard desenvolvida em Python com Streamlit e Plotly a um agente conversacional integrado à API do OpenRouter. Dessa forma, além de visualizar indicadores e tendências comerciais, o usuário pode realizar perguntas em português e receber respostas fundamentadas em métricas calculadas diretamente sobre a base de dados.

---

## Sobre o Projeto

O Data Pilot consiste no desenvolvimento de uma aplicação de análise de vendas que integra visualização de dados e Inteligência Artificial Generativa em uma única interface.

O projeto parte de uma base estruturada de transações comerciais e contempla um fluxo de preparação, análise e disponibilização dos dados. A dashboard apresenta indicadores de desempenho e visualizações temporais, enquanto o agente de IA permite explorar as informações por meio de perguntas em linguagem natural.

Um dos princípios centrais da arquitetura é a separação entre o processamento dos dados e a interpretação das respostas: os cálculos são executados por funções implementadas em Python, enquanto o modelo de linguagem interpreta os resultados e os apresenta de maneira contextualizada.

## Objetivos

O projeto foi desenvolvido para:

- Transformar uma base de vendas em uma dashboard interativa.
- Apresentar indicadores relevantes para o acompanhamento do desempenho comercial.
- Permitir a segmentação das informações por categoria de produto.
- Explorar a evolução mensal da receita.
- Integrar Inteligência Artificial Generativa à análise de dados.
- Permitir consultas em linguagem natural por meio de um agente conversacional.
- Utilizar Function Calling para conectar o modelo de linguagem a funções de cálculo implementadas em Python.
- Garantir que as respostas quantitativas sejam fundamentadas nos resultados obtidos a partir da base de dados.

## Dataset

O projeto utiliza uma base de dados de vendas disponibilizada para o desafio, armazenada no arquivo `sales.csv`.

A base contém 500 registros e 10 variáveis relacionadas às transações comerciais.

| Variável | Descrição |
|---|---|
| `pedido_id` | Identificador do pedido |
| `data` | Data da transação |
| `produto` | Produto comercializado |
| `categoria` | Categoria do produto |
| `cliente_id` | Identificador do cliente |
| `cidade` | Cidade associada à venda |
| `canal` | Canal de comercialização |
| `quantidade` | Quantidade de itens vendidos |
| `preco_unitario` | Preço unitário do produto |
| `status` | Situação do pedido |

O conjunto contempla pedidos concluídos e cancelados, permitindo analisar tanto o desempenho comercial quanto a ocorrência de cancelamentos.

## Preparação e Tratamento dos Dados

Antes da construção da dashboard, foi implementado um processo de preparação dos dados utilizando Pandas.

O tratamento contempla:

- Conversão e padronização das datas.
- Normalização dos valores da variável de status.
- Verificação e tratamento de registros duplicados.
- Conversão das variáveis numéricas para os formatos adequados.
- Criação da variável de receita, calculada a partir da quantidade multiplicada pelo preço unitário.
- Exportação da base tratada para utilização pela aplicação.

A base processada é armazenada em `sales_clean.csv`, permitindo separar a etapa de preparação dos dados da execução da dashboard.

Os pedidos cancelados são preservados na base tratada. Entretanto, as métricas de desempenho comercial consideram apenas os pedidos concluídos, enquanto a taxa de cancelamento utiliza o total de pedidos como referência.

## Dashboard Interativa

A interface foi desenvolvida utilizando Streamlit e Plotly, permitindo explorar os dados por meio de indicadores e visualizações interativas.

### Indicadores de Desempenho

A dashboard apresenta os seguintes indicadores:

- **Receita total:** soma dos valores dos pedidos concluídos.
- **Total de pedidos:** quantidade de pedidos concluídos.
- **Ticket médio:** receita total dividida pela quantidade de pedidos concluídos.
- **Clientes únicos:** quantidade de clientes distintos associados aos pedidos concluídos.
- **Taxa de cancelamento:** proporção de pedidos cancelados em relação ao total de pedidos.

### Filtros e Segmentação

A aplicação disponibiliza um filtro por categoria de produto, permitindo atualizar os indicadores e as análises conforme o segmento selecionado.

### Visualização Temporal

Foi implementado um gráfico interativo de receita mensal, permitindo acompanhar a evolução do desempenho comercial ao longo do período analisado.

A visualização considera os pedidos concluídos e permite observar variações na receita entre os meses.

## Agente de Inteligência Artificial

Um dos principais diferenciais do Data Pilot é a integração de um agente conversacional capaz de responder perguntas sobre os dados de vendas.

A integração utiliza a API do OpenRouter para acessar modelos de linguagem, com o modelo `openrouter/free`.

O agente foi desenvolvido para interagir em português e responder perguntas relacionadas aos indicadores e às informações disponíveis na base.

### Function Calling

Para evitar que o modelo de linguagem produza resultados quantitativos sem consultar os dados, foi implementada uma arquitetura baseada em Function Calling.

Nesse mecanismo, o modelo identifica quando uma pergunta exige um cálculo e solicita a execução de uma ferramenta específica.

As funções são executadas em Python, utilizando os dados carregados pela aplicação. O resultado é então disponibilizado ao modelo, que constrói uma resposta em linguagem natural.

Foram implementadas as seguintes ferramentas:

| Ferramenta | Finalidade |
|---|---|
| `calcular_receita_total` | Calcula a receita dos pedidos concluídos |
| `calcular_total_pedidos` | Retorna a quantidade de pedidos concluídos |
| `calcular_ticket_medio` | Calcula o ticket médio |
| `calcular_clientes_unicos` | Identifica a quantidade de clientes distintos |
| `calcular_taxa_cancelamento` | Calcula a proporção de pedidos cancelados |

As ferramentas permitem consultas gerais ou segmentadas por categoria, quando aplicável.

### Separação entre Cálculo e Interpretação

A arquitetura estabelece uma divisão de responsabilidades:

1. O usuário envia uma pergunta em linguagem natural.
2. O modelo de linguagem interpreta a solicitação.
3. Quando necessário, o modelo solicita a execução de uma ferramenta.
4. A aplicação executa a função correspondente em Python.
5. O resultado do cálculo é enviado de volta ao modelo.
6. O agente interpreta o resultado e apresenta uma resposta contextualizada ao usuário.

Dessa maneira, o modelo de linguagem atua como interface de interpretação e comunicação, enquanto os cálculos quantitativos permanecem sob responsabilidade do código Python.

### Histórico de Conversação

O chat mantém o histórico das mensagens durante a utilização da aplicação, permitindo que o usuário desenvolva consultas contextualizadas sem precisar repetir todas as informações a cada interação.

Também foi implementada uma funcionalidade para limpar a conversa e iniciar uma nova interação.

## Tecnologias e Ferramentas

### Linguagem de Programação
- Python

### Análise e Preparação de Dados
- Pandas
- NumPy

### Visualização e Desenvolvimento da Interface
- Streamlit
- Plotly

### Inteligência Artificial
- OpenRouter API
- OpenAI Python SDK
- Function Calling

### Configuração e Ambiente
- Python-dotenv
- Git
- GitHub

## Estrutura do Projeto

O projeto foi organizado em módulos independentes, separando a interface, as métricas e a integração com o agente de IA.

```text
data-pilot/
│
├── app.py
├── agent.py
├── metrics.py
│
├── sales.csv
├── sales_clean.csv
│
├── .env.example
├── .gitignore
├── requirements.txt
│
└── README.md
```

| Arquivo | Responsabilidade |
|---|---|
| `app.py` | Interface Streamlit, dashboard e chat |
| `agent.py` | Integração com OpenRouter e gerenciamento do agente |
| `metrics.py` | Implementação das funções de cálculo dos indicadores |
| `sales.csv` | Base de dados original |
| `sales_clean.csv` | Base de dados após o tratamento |
| `.env.example` | Modelo de configuração das variáveis de ambiente |
| `.gitignore` | Arquivos e diretórios ignorados pelo Git |
| `requirements.txt` | Dependências necessárias para executar o projeto |

## Instalação e Execução

### 1. Clonar o Repositório

```bash
git clone https://github.com/comodoro-jeff/data-pilot.git
```

Acesse o diretório:

```bash
cd data-pilot
```

### 2. Criar um Ambiente Virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual.

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux:**

```bash
source .venv/bin/activate
```

### 3. Instalar as Dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar a API do OpenRouter

Crie um arquivo chamado `.env` na raiz do projeto e configure sua chave de API:

```env
OPENROUTER_API_KEY=sua_chave_aqui
```

O arquivo `.env` não deve ser enviado ao GitHub, pois contém informações sensíveis. O repositório disponibiliza o arquivo `.env.example` como referência para configuração.

### 5. Executar a Aplicação

Com o ambiente configurado, execute:

```bash
streamlit run app.py
```

A aplicação será disponibilizada localmente pelo Streamlit.

## Capturas de Tela

As imagens abaixo deverão apresentar as principais funcionalidades da aplicação.

### Dashboard

![Dashboard do Data Pilot](docs/images/dashboard.png)

### Agente de Inteligência Artificial

![Chat com o agente de IA](docs/images/chat.png)

> As imagens devem ser adicionadas ao diretório `docs/images/`, mantendo os nomes utilizados neste README.

## Limitações

O Data Pilot foi desenvolvido como uma solução experimental para demonstrar a integração entre análise de dados, visualização interativa e Inteligência Artificial Generativa.

As respostas do agente dependem da qualidade dos dados disponíveis, das ferramentas implementadas e do comportamento do modelo de linguagem utilizado.

Além disso, a disponibilidade e o desempenho dos modelos acessados pelo OpenRouter podem variar. A aplicação também depende de conectividade com a API para disponibilizar a funcionalidade conversacional.

Portanto, o projeto deve ser entendido como uma prova de conceito, não como uma plataforma de Business Intelligence pronta para utilização corporativa em produção.

## Possíveis Melhorias

Como possibilidades de evolução, destacam-se:

- Ampliação das ferramentas disponíveis para o agente de IA.
- Implementação de novos indicadores e visualizações.
- Inclusão de filtros por período, cidade e canal de vendas.
- Expansão das análises temporais.
- Implementação de testes automatizados para as funções de métricas.
- Evolução da arquitetura do agente para suportar consultas mais complexas.

## Contexto do Projeto

O Data Pilot foi desenvolvido como parte de um desafio prático com foco na aplicação de conhecimentos de Análise de Dados, Business Intelligence, desenvolvimento de aplicações Python e Inteligência Artificial Generativa.

O trabalho contempla desde a preparação da base de dados até a construção de uma interface interativa e a integração de um agente conversacional com capacidade de utilizar ferramentas externas para realizar cálculos.

**Principais conceitos:** Preparação de Dados, Análise de Dados, Indicadores de Desempenho, Business Intelligence, Visualização de Dados, Streamlit, Engenharia de Prompt, Function Calling e Inteligência Artificial Generativa.
