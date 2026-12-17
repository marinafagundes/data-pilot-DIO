
from pathlib import Path
import numpy as np
import pandas as pd

# Gerador de números aleatórios com semente fixa
# Isso garante que o dataset possa ser reproduzido
rng = np.random.default_rng(42)

# Quantidade inicial de transações
n = 10_000

# Geração de datas aleatórias ao longo de 2025
start_date = pd.Timestamp('2025-01-01')
dates = start_date + pd.to_timedelta(
    rng.integers(0, 365, n), unit='D'
)

# Cadastro de 800 clientes
customers = pd.DataFrame({
    'cliente_id': range(1, 801),
    'faixa_etaria': rng.choice(
        ['18-25', '26-35', '36-50', '51+'], 800
    ),
    'regiao': rng.choice(
        ['Sudeste', 'Sul', 'Nordeste', 'Norte', 'Centro-Oeste'], 800
    )
})

# Categorias possíveis de transação
categories = [
    'Alimentação', 'Compras', 'Transporte',
    'Lazer', 'Saúde', 'Educação'
]

# Seleção de categorias com probabilidades diferentes
# A partir de novembro, a categoria Compras ganha maior participação
selected_categories = []

for month in dates.month:
    probabilities = (
        [.32, .19, .20, .13, .09, .07]
        if month < 11
        else [.24, .40, .13, .11, .07, .05]
    )

    selected_categories.append(
        rng.choice(categories, p=probabilities)
    )

# Valores-base por categoria
base_values = dict(zip(
    categories,
    [75, 170, 45, 110, 150, 220]
))

# Geração dos valores das transações
values = np.round([
    base_values[category] * rng.lognormal(0, .65)
    for category in selected_categories
], 2)

# Métodos de pagamento
methods = [
    rng.choice(
        ['Pix', 'Crédito', 'Débito'],
        p=[
            .25 + .025 * (month - 1),
            .45 - .015 * (month - 1),
            .30 - .01 * (month - 1)
        ]
    )
    for month in dates.month
]

# Montagem do DataFrame e associação dos dados dos clientes
df = pd.DataFrame({
    'transacao_id': range(1, n + 1),
    'cliente_id': rng.integers(1, 801, n),
    'data': dates.strftime('%Y-%m-%d'),
    'valor': values,
    'categoria': selected_categories,
    'tipo': methods
}).merge(customers, on='cliente_id')

# Introdução intencional de valores ausentes
df.loc[0:19, 'valor'] = np.nan

# Introdução intencional de datas inválidas
df.loc[20:29, 'data'] = 'inválida'

# Introdução intencional de inconsistências textuais
df.loc[30:39, 'categoria'] = ' compras '

# Duplicação intencional de algumas transações
df = pd.concat([df, df.iloc[40:65]], ignore_index=True)

# --------------------------------------------------
# SALVAMENTO DO DATASET
# --------------------------------------------------

# Identifica a raiz do projeto
project_root = Path(__file__).resolve().parent.parent

# Define a pasta onde o dataset será armazenado
data_dir = project_root / 'data'

# Cria a pasta caso ela ainda não exista
data_dir.mkdir(parents=True, exist_ok=True)

# Define o caminho completo do arquivo CSV
output_path = data_dir / 'transacoes.csv'

# Embaralha as transações e salva o dataset
df.sample(frac=1, random_state=42).to_csv(
    output_path,
    index=False
)

print(f'Dataset gerado com sucesso: {output_path}')
