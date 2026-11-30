
import os
import unittest
from unittest.mock import patch

from llm_service import analisar_resumo


class TestLogs(unittest.TestCase):

    @patch.dict(os.environ, {
        "GROQ_API_KEY": "credencial_ficticia_confidencial"
    }, clear=True)
    @patch("llm_service.Groq")
    def test_logs_sem_dados_sensiveis(self, mock_groq):
        resposta = mock_groq.return_value.chat.completions.create
        resposta.return_value.choices = [
            type(
                "Choice",
                (),
                {
                    "message": type(
                        "Message",
                        (),
                        {"content": "Resposta cientifica confidencial"}
                    )()
                }
            )()
        ]

        with self.assertLogs("sciscreen", level="INFO") as registros:
            resultado = analisar_resumo("Resumo cientifico confidencial")

        logs = "\n".join(registros.output)

        self.assertEqual(resultado, "Resposta cientifica confidencial")
        self.assertIn("Analise iniciada.", logs)
        self.assertIn("Resposta recebida", logs)

        self.assertNotIn("credencial_ficticia_confidencial", logs)
        self.assertNotIn("Resumo cientifico confidencial", logs)
        self.assertNotIn("Resposta cientifica confidencial", logs)

    @patch.dict(os.environ, {}, clear=True)
    def test_log_credencial_ausente(self):
        with self.assertLogs("sciscreen", level="WARNING") as registros:
            resultado = analisar_resumo("Teste")

        self.assertIn(
            "Credencial da API ausente.",
            "\n".join(registros.output)
        )

        self.assertEqual(
            resultado,
            "ERRO: Chave da API nao configurada."
        )

    @patch.dict(os.environ, {
        "GROQ_API_KEY": "chave_ficticia"
    }, clear=True)
    @patch("llm_service.Groq")
    def test_log_falha_sem_expor_excecao(self, mock_groq):
        mock_groq.return_value.chat.completions.create.side_effect = (
            RuntimeError("Informacao confidencial da excecao")
        )

        with self.assertLogs("sciscreen", level="ERROR") as registros:
            resultado = analisar_resumo("Teste")

        logs = "\n".join(registros.output)

        self.assertIn("Falha inesperada na comunicacao.", logs)
        self.assertNotIn("Informacao confidencial da excecao", logs)

        self.assertEqual(
            resultado,
            "ERRO: Falha inesperada na comunicacao."
        )


if __name__ == "__main__":
    unittest.main()
