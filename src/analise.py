import numpy as np
import pandas as pd
import plotly.express as px


def clean_data(df):
    df = df.copy()
    df['data'] = pd.to_datetime(df['data'], errors='coerce')
    df['valor'] = pd.to_numeric(df['valor'], errors='coerce')
    df['categoria'] = df['categoria'].str.strip().str.capitalize().replace('', pd.NA)
    df = df.dropna(subset=['transacao_id', 'data', 'valor', 'categoria'])
    valid_values = df['valor'].gt(0) & np.isfinite(df['valor'])
    df = df[valid_values].drop_duplicates(subset='transacao_id').copy()
    df['mes'] = df['data'].dt.strftime('%Y-%m')
    return df


def summarize(df):
    return {'transacoes': len(df), 'volume_brl': round(float(df['valor'].sum()), 2),
            'ticket_medio_brl': round(float(df['valor'].mean()), 2),
            'receita_media_cliente_brl': round(float(df.groupby('cliente_id')['valor'].sum().mean()), 2)
            }


def by_category(df):
    return df.groupby('categoria')['valor'].sum().sort_values(ascending=False).round(2)


def by_month(df):
    return df.groupby('mes')['valor'].agg(['sum', 'count']).round(2).rename(columns={'sum':'volume_brl','count':'transacoes'})


def pix_by_month(df):
    pix = df['tipo'].astype('string').str.strip().str.lower().eq('pix').fillna(False)
    return df.assign(pix=pix).groupby('mes')['pix'].mean().mul(100).round(2)


def by_region(df):
    return df.groupby('regiao')['valor'].agg(['sum', 'count']).round(2).rename(columns={'sum':'volume_brl','count':'transacoes'})


def by_age(df):
    return df.groupby('faixa_etaria')['valor'].agg(['sum', 'count']).round(2).rename(columns={'sum':'volume_brl','count':'transacoes'})


def create_charts(df):
    categories = by_category(df).reset_index()
    monthly = by_month(df).reset_index()
    age = by_age(df).reset_index()
    regions = by_region(df).reset_index()

    fig_cat = px.bar(
        categories, x='categoria', y='valor', title='Volume por categoria (R$)'
    )
    fig_mon = px.line(
        monthly,
        x='mes',
        y='volume_brl',
        markers=True,
        title='Volume mensal (R$)',
    )
    fig_age = px.bar(
        age, x='faixa_etaria', y='volume_brl', title='Volume por faixa etária (R$)'
    )
    fig_reg = px.bar(
        regions, x='regiao', y='volume_brl', title='Volume por região (R$)'
    )

    figs = (fig_cat, fig_mon, fig_age, fig_reg)

    for fig in figs:
        fig.update_yaxes(tickprefix='R$ ', separatethousands=True)
        fig.update_layout(template='plotly_white', xaxis_title='', yaxis_title='')

    return figs
