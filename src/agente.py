import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from src.analise import summarize, by_category, by_month, pix_by_month, by_region, by_age

load_dotenv()


def create_data_agent(df):
    @tool
    def indicators() -> dict:
        """Retorna total de transações, volume, ticket médio e receita média por cliente em reais."""
        return summarize(df)

    @tool
    def categories() -> dict:
        """Retorna o volume em reais por categoria de consumo."""
        return by_category(df).to_dict()

    @tool
    def months() -> dict:
        """Retorna volume em reais e quantidade de transações por mês."""
        return by_month(df).to_dict(orient='index')

    @tool
    def pix_share() -> dict:
        """Retorna o percentual das transações feitas por Pix em cada mês."""
        return pix_by_month(df).to_dict()

    @tool
    def regions() -> dict:
            """Retorna volume em reais e quantidade de transações por região geográfica do país (Norte, Sul, Nordeste, Sudeste e Centro-Oeste)."""
            return by_region(df).to_dict(orient='index')

    @tool
    def ages() -> dict:
            """Retorna volume em reais e quantidade de transações por faixa etária e/ou idade."""
            return by_age(df).to_dict(orient='index')
    
    return create_agent(
        model=ChatOpenAI(
            model=os.getenv('OPENROUTER_MODEL', 'openrouter/free'),
            api_key=os.environ['OPENROUTER_API_KEY'],
            base_url='https://openrouter.ai/api/v1',
        ),
        tools=[indicators, categories, months, pix_share, regions, ages],
        system_prompt=('Você é um analista de dados. Responda em português. '
                       'Consulte as ferramentas antes de fazer afirmações numéricas. '
                       'Cite números, períodos e unidades; não invente dados. '
                       'Diferencie observação de hipótese e informe limitações. '
                       'Não faça recomendações individuais de crédito.')
    )
