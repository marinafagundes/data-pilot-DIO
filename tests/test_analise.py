
from unittest import TestCase

import pandas as pd

from src.analise import (
    clean_data,
    pix_by_month,
    summarize,
    by_region,
    by_age
)


class TestAnalysis(TestCase):

    def test_clean_data_drops_infinite_values(self) -> None:
        df = pd.DataFrame({
            'transacao_id': [1, 2, 3],
            'data': '2025-01-01',
            'valor': ['inf', '-inf', '10'],
            'categoria': 'Compras',
        })

        self.assertEqual(
            clean_data(df)['transacao_id'].tolist(),
            [3]
        )

    def test_clean_data_drops_blank_category(self) -> None:
        df = pd.DataFrame({
            'transacao_id': [1, 2],
            'data': '2025-01-01',
            'valor': 10,
            'categoria': [' \t ', ' compras '],
        })

        self.assertEqual(
            clean_data(df)['categoria'].tolist(),
            ['Compras']
        )

    def test_pix_by_month_ignores_case_and_surrounding_spaces(self) -> None:
        df = pd.DataFrame({
            'mes': '2025-01',
            'tipo': ['Pix', '  pIX\t', 'crédito', None],
        })

        self.assertEqual(
            pix_by_month(df).to_dict(),
            {'2025-01': 50.0}
        )

    def test_summarize(self) -> None:
        df = pd.DataFrame({
            'cliente_id': [1, 1, 2],
            'valor': [10, 20, 30],
        })

        self.assertEqual(
            summarize(df),
            {
                'transacoes': 3,
                'volume_brl': 60.0,
                'ticket_medio_brl': 20.0,
                'receita_media_cliente_brl': 30.0
            }
        )

    def test_by_region(self) -> None:
        df = pd.DataFrame({
            'regiao': ['Sudeste', 'Sul', 'Nordeste', 'Sudeste'],
            'valor': [1000, 2000, 3000, 500],
        })

        expected = {
            'Nordeste': {
                'volume_brl': 3000.0,
                'transacoes': 1
            },
            'Sudeste': {
                'volume_brl': 1500.0,
                'transacoes': 2
            },
            'Sul': {
                'volume_brl': 2000.0,
                'transacoes': 1
            }
        }

        self.assertEqual(
            by_region(df).to_dict(orient='index'),
            expected
        )

    def test_by_age(self) -> None:
        df = pd.DataFrame({
            'faixa_etaria': ['18-25', '26-35', '36-50', '36-50'],
            'valor': [1000, 2000, 3000, 500],
        })

        expected = {
            '18-25': {
                'volume_brl': 1000.0,
                'transacoes': 1
            },
            '26-35': {
                'volume_brl': 2000.0,
                'transacoes': 1
            },
            '36-50': {
                'volume_brl': 3500.0,
                'transacoes': 2
            }
        }

        self.assertEqual(
            by_age(df).to_dict(orient='index'),
            expected
        )
