import hashlib
import io
import os
from pathlib import Path

import pandas as pd
import streamlit as st

from src.agente import create_data_agent
from src.analise import create_charts, clean_data, summarize

st.set_page_config(page_title="Assistente de análise", layout="wide")
st.title("Assistente inteligente de análise de dados")
st.caption("Demonstração educacional • use somente dados fictícios")
uploaded_file = st.file_uploader("CSV no formato da aula", type="csv")
content = (
    uploaded_file.getvalue()
    if uploaded_file
    else (Path(__file__).parent / "data" / "transacoes.csv").read_bytes()
)
try:
    df = clean_data(pd.read_csv(io.BytesIO(content)))
    if df.empty or not {"tipo", "cliente_id"}.issubset(df.columns):
        raise ValueError("Dados vazios ou colunas ausentes.")
except (ValueError, KeyError, AttributeError, pd.errors.ParserError) as e:
    st.error(f"CSV incompatível: {e}")
    st.stop()

summary = summarize(df)
transactions_column, volume_column, average_column, revenue_column = st.columns(4)
transactions_column.metric("Transações", summary["transacoes"])
volume_column.metric("Volume (R$)", f"{summary['volume_brl']:,.2f}")
average_column.metric("Ticket médio (R$)", f"{summary['ticket_medio_brl']:,.2f}")
revenue_column.metric("Receita média por cliente (R$)", f"{summary['receita_media_cliente_brl']:,.2f}")
for fig in create_charts(df):
    st.plotly_chart(fig, width="stretch")

st.subheader("Converse com seus dados")
if not os.getenv("OPENROUTER_API_KEY"):
    st.info("Configure OPENROUTER_API_KEY no terminal para ativar o agente.")
    st.stop()

dataset_id = hashlib.sha256(content).hexdigest()
if st.session_state.get("dataset_id") != dataset_id:
    st.session_state.dataset_id = dataset_id
    st.session_state.history = []
for message in st.session_state.history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if question := st.chat_input("Quais categorias movimentaram mais dinheiro?"):
    st.session_state.history.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Consultando os indicadores..."):
                agent = create_data_agent(df)
                result = agent.invoke({"messages": st.session_state.history})
                response = result["messages"][-1].content
                if not isinstance(response, str):
                    response = "\n".join(
                        x.get("text", "") for x in response if isinstance(x, dict)
                    )
            st.write(response)
            st.session_state.history.append(
                {"role": "assistant", "content": response}
            )
        except Exception:
            st.error("Falha na consulta. Verifique a chave, o modelo e a conexão.")
            st.session_state.history.pop()
