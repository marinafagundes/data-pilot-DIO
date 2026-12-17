
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase


class TestDatasetGenerator(TestCase):

    def test_generates_dataset_at_project_root(self):

        # Cria um diretório temporário para simular a raiz do projeto
        with TemporaryDirectory() as directory:
            root = Path(directory)

            # Cria a pasta scripts dentro do diretório temporário
            (root / "scripts").mkdir()

            # Define onde o script será copiado
            script = root / "scripts" / "gerar_dataset.py"

            # Localiza o script original no projeto
            original_script = (
                Path(__file__).resolve().parents[1]
                / "scripts"
                / script.name
            )

            # Copia o script original para o ambiente temporário
            shutil.copy2(original_script, script)

            # Executa o script usando o Python do ambiente virtual
            subprocess.run(
                [sys.executable, str(script)],
                check=True
            )

            # Verifica se o dataset foi criado na raiz do projeto temporário
            dataset = root / "data" / "transacoes.csv"
            self.assertTrue(dataset.is_file())

            # Verifica se o CSV contém exatamente 10.025 registros
            # + 1 linha de cabeçalho = 10.026 linhas
            self.assertEqual(
                len(dataset.read_text(encoding="utf-8").splitlines()),
                10026
            )
