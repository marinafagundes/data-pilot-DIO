# Do Dataset ao Insight

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-Agents-1C3C3C?logo=langchain&logoColor=white)](https://docs.langchain.com/)
[![OpenRouter](https://img.shields.io/badge/OpenRouter-Free%20Models-6366F1)](https://openrouter.ai/openrouter/free)

Aplicação de análise de dados financeiros com Python e agentes de IA, desenvolvida para o projeto final: **Do Dataset ao Insight: Análise de Dados com Python e Agentes de IA**, no contexto da formação da DIO com o Santander.

O projeto utiliza um conjunto de transações bancárias fictícias para demonstrar como ler e tratar dados com Pandas, calcular indicadores, criar gráficos com Plotly e disponibilizar essas análises para um agente de IA. A interface é construída com Streamlit e permite consultar os resultados em linguagem natural.

> Os dados são sintéticos e não representam transações ou clientes reais do Santander. Este é um projeto educacional.

[Primeiros passos](#primeiros-passos) · [Arquitetura](#arquitetura) · [Dataset](#dataset) · [Agente de IA](#agente-de-ia)

## Resolução do desafio

- Foram adicionados dois gráficos (referentes às faixas etárias e às regiões geográficas).
- Foram introduzidas duas novas @tools (referentes às faixas etárias e às regiões geográficas).
- Foi adicionada uma nova métrica: receita média por cliente.
- Foram criados novos testes unitários.
- README.md foi atualizado para refletir a evolução do projeto. 

## Primeiros passos

### Pré-requisitos

- Python 3.11 ou 3.12 (recomendado).
- Git, caso utilize o clone do repositório.
- Uma chave de API do [OpenRouter](https://openrouter.ai/keys) para utilizar o chat.
- Conexão com a internet para instalar as dependências e consultar o modelo de IA.

O dashboard pode ser utilizado sem uma chave de API.

### 1. Obtenha o código

No GitHub, utilize **Code > Download ZIP** ou copie a URL HTTPS em **Code** para clonar o repositório:

```bash
git clone https://github.com/marinafagundes/data-pilot-DIO
cd data-pilot-DIO
```

Para clonar por SSH, configure uma chave SSH no GitHub. Se você baixou o ZIP, extraia o conteúdo e abra um terminal na pasta que contém `app.py`.

### 2. Configure o ambiente

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Se o arquivo `.env` já existir, preserve-o em vez de copiá-lo novamente.

### 3. Configure o OpenRouter

Crie uma chave em [openrouter.ai/keys](https://openrouter.ai/keys) e edite o arquivo `.env`:

```dotenv
OPENROUTER_API_KEY=sua_chave_aqui
OPENROUTER_MODEL=openrouter/free
```

| Variável | Descrição |
| --- | --- |
| `OPENROUTER_API_KEY` | Chave necessária para habilitar o chat. |
| `OPENROUTER_MODEL` | Identificador do modelo. O padrão é `openrouter/free`. |

O `openrouter/free` seleciona um modelo gratuito disponível que seja compatível com os recursos solicitados, incluindo chamadas de ferramentas. É possível usar outro identificador de modelo compatível com *tool calling* sem alterar o código Python. Consulte o [catálogo de modelos gratuitos](https://openrouter.ai/collections/free-models). Modelos pagos podem gerar custos.

> Não envie o arquivo `.env` ao GitHub. O `.gitignore` já exclui esse arquivo; compartilhe apenas o `.env.example`.

### 4. Execute a aplicação

Com o ambiente virtual ativo:

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

Acesse [http://localhost:8501](http://localhost:8501). O arquivo `data/transacoes.csv` será carregado automaticamente.

<details>
<summary>Inicialização automática</summary>

Os scripts abaixo criam o ambiente virtual, instalam as dependências e executam o Streamlit. Configure o `.env` conforme a etapa anterior se quiser utilizar o chat.

Linux / macOS:

```bash
bash iniciar.sh
```

Windows (PowerShell):

```powershell
.\iniciar.bat
```

</details>

### 5. Execute os testes

Com o ambiente virtual ativo, para executar os testes unitários, rode o comando:

```bash
python -m unittest discover -v
```


## Utilização

O dashboard apresenta quatro indicadores e quatro gráficos. Depois de configurar a chave, utilize o chat para fazer perguntas sobre os dados, por exemplo:

- Qual categoria de consumo teve o maior volume financeiro?
- Em qual mês tivemos o maior número de transações?
- Como a participação do Pix mudou entre janeiro e dezembro?
- Quais três conclusões podemos tirar dos dados? Apresente os números que sustentam cada uma.

Compare as respostas do agente com os indicadores e gráficos. Os valores são calculados em Python, mas a interpretação do modelo ainda pode conter erros.

## Arquitetura

O código de análise é separado da interface e do agente. Dessa forma, as mesmas funções utilizadas para calcular os indicadores do dashboard podem ser chamadas pelo agente.

```mermaid
flowchart TD
    CSV[(Arquivo CSV)] --> ETL["Pandas: leitura e limpeza"]
    ETL --> DF[(DataFrame tratado)]
    DF --> A["Funções de análise"]
    A --> D["Dashboard: Streamlit + Plotly"]
    U[Usuário] --> C["Chat: Streamlit"]
    C --> L["Agente LangChain"]
    L <-->|Pergunta e resultados| O["OpenRouter: modelo de IA"]
    L <-->|Tool calling| T["Ferramentas Python"]
    T --> A
    L --> R["Resposta em linguagem natural"]
    R --> C
```

| Componente | Responsabilidade |
| --- | --- |
| Pandas e NumPy | Geração, tratamento e análise dos dados. |
| Plotly | Criação dos gráficos interativos. |
| Streamlit | Interface web, upload de CSV e histórico de conversa. |
| LangChain | Orquestração do agente e execução das ferramentas. |
| OpenRouter | Acesso aos modelos de linguagem por API. |
| python-dotenv | Carregamento das variáveis de ambiente. |

### Estrutura do projeto

```text
data-pilot-DIO
├── .env.example          # Exemplo de configuração
├── .gitignore
├── AGENTS.md             # Guia para contribuidores
├── app.py                # Interface Streamlit
├── src/
│   ├── agente.py         # Modelo, ferramentas e agente
│   └── analise.py        # ETL, indicadores e gráficos
├── scripts/
│   └── gerar_dataset.py  # Geração de dados sintéticos
├── tests/
│   ├── __init__.py
│   ├── test_analise.py   # Testes de análise
│   └── test_dataset_generator.py  # Teste de geração
├── data/
    └── transacoes.csv        # Dataset da aula
├── iniciar.sh            # Inicialização Linux/macOS
├── iniciar.bat           # Inicialização Windows
├── requirements.txt      # Dependências Python
├── slides.html           # Apresentação da aula
└── README.md
```

O arquivo `.env` é criado localmente e não faz parte da estrutura versionada.

## Dataset

O dataset contém transações fictícias realizadas entre janeiro e dezembro de 2025. Foram inseridos problemas de qualidade de dados para praticar o processo de ETL, além de padrões de consumo e de utilização do Pix para explorar na análise.

| Campo | Descrição |
| --- | --- |
| `transacao_id` | Identificador da transação. |
| `cliente_id` | Identificador fictício do cliente. |
| `data` | Data da transação. |
| `valor` | Valor em reais. |
| `categoria` | Categoria de consumo. |
| `tipo` | Meio de pagamento: Pix, crédito ou débito. |
| `faixa_etaria` | Faixa etária fictícia do cliente. |
| `regiao` | Região geográfica fictícia do cliente. |

### ETL (Extract, Transform, Load)

A leitura do CSV é realizada com `pandas.read_csv`. A função `clean_data`, em `src/analise.py`, prepara o DataFrame:

1. Converte datas e valores para os tipos apropriados.
2. Padroniza os nomes das categorias.
3. Remove registros sem dados essenciais, valores não positivos e IDs de transações duplicados.
4. Cria a coluna `mes` no formato `YYYY-MM`.

Na aplicação, os dados tratados ficam disponíveis em memória. Na aula, também é possível exportá-los para um novo CSV.

Para recriar o dataset com a semente aleatória `42`:

```bash
python scripts/gerar_dataset.py
```

Esse comando sobrescreve `data/transacoes.csv`. O arquivo original já acompanha o repositório e não precisa ser gerado para executar a aplicação.

### Resultados de referência

| Indicador | Valor |
| --- | ---: |
| Registros antes da limpeza | 10.025 |
| Transações após a limpeza | 9.970 |
| Volume financeiro | R$ 1.385.862,08 |
| Ticket médio | R$ 139,00 |
| Receita média por cliente | R$ 1.732,33 |
| Volume da categoria Compras | R$ 468.182,81 |
| Participação do Pix em janeiro | 24,02% |
| Participação do Pix em dezembro | 54,45% |

Esses valores referem-se ao CSV distribuído com a aula. A participação do Pix representa a porcentagem **da quantidade de transações**, não do volume financeiro.

## Agente de IA

O agente é criado com `create_agent`, do LangChain, e recebe um conjunto de funções decoradas com `@tool`. Quando uma pergunta exige uma consulta aos dados, o modelo pode solicitar a execução de uma dessas funções. O resultado volta para o modelo, que o utiliza para formular a resposta.

| Ferramenta | Retorno |
| --- | --- |
| `indicators` | Total de transações, volume financeiro, ticket médio e receita média por cliente. |
| `categories` | Volume financeiro agrupado por categoria. |
| `months` | Volume financeiro e quantidade de transações por mês. |
| `pix_share` | Percentual de transações feitas por Pix em cada mês. |
| `ages` | Volume financeiro e quantidade de transações por faixa etária. |
| `regions` | Volume financeiro e quantidade de transações por região geográfica. |

O agente não executa código Python arbitrário gerado pelo modelo. Seu acesso aos dados está limitado às ferramentas implementadas. Consultas fora desse escopo podem exigir novas ferramentas.

### Configuração do modelo

A integração utiliza `ChatOpenAI`, do pacote `langchain-openai`, com a URL da API do OpenRouter:

```python
model = ChatOpenAI(
    model=os.getenv("OPENROUTER_MODEL", "openrouter/free"),
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)
```

Apesar do nome da classe, as requisições são direcionadas ao OpenRouter. Não é necessário possuir uma chave da OpenAI.

## Problemas comuns

| Problema | O que verificar |
| --- | --- |
| Chat desativado | Chave no `.env` ou na variável de ambiente `OPENROUTER_API_KEY`. |
| Erro na consulta ao modelo | Chave, conexão, cota de requisições e disponibilidade do modelo. |
| CSV incompatível | Nomes das colunas e formato dos dados, conforme o dataset da aula. |
| Dependência não encontrada | Ambiente virtual ativo e instalação de `requirements.txt`. |

## Limitações e privacidade

- A aplicação foi desenvolvida para estudo, não para uso em produção ou decisões de crédito.
- O OpenRouter recebe as perguntas, o histórico enviado ao agente e os resultados das ferramentas. Utilize apenas dados fictícios.
- Os modelos gratuitos possuem limites de requisições e disponibilidade variável. O roteamento automático também pode alterar a qualidade e o tempo das respostas.
- As conclusões apresentadas pelo modelo devem ser verificadas com os dados.

## Contribuições

Sugestões, correções e extensões do projeto são bem-vindas. Para reportar um problema, abra uma issue com os passos para reproduzi-lo, a versão do Python e a mensagem de erro, sem incluir chaves de API ou dados pessoais.

Caso queira praticar, experimente adicionar um novo indicador, criar uma ferramenta para análise por região ou escrever testes unitários para as funções de `src/analise.py`.

## Referências

- [Python](https://docs.python.org/3/)
- [Pandas](https://pandas.pydata.org/docs/)
- [Plotly Express](https://plotly.com/python/plotly-express/)
- [Streamlit](https://docs.streamlit.io/)
- [LangChain — Agents](https://docs.langchain.com/oss/python/langchain/agents)
- [OpenRouter — Free Models Router](https://openrouter.ai/openrouter/free)
