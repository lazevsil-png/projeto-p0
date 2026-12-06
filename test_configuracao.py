
import os
import unittest
from unittest.mock import patch

from llm_service import carregar_parametros, analisar_resumo, ErroConfiguracao


class TestConfiguracao(unittest.TestCase):

    @patch.dict(os.environ, {}, clear=True)
    def test_valores_padrao(self):
        parametros = carregar_parametros()

        self.assertEqual(parametros["modelo"], "openai/gpt-oss-20b")
        self.assertEqual(parametros["timeout"], 30.0)
        self.assertEqual(parametros["temperatura"], 0.2)
        self.assertEqual(parametros["max_tokens"], 1500)

    @patch.dict(os.environ, {
        "LLM_MODEL": "modelo-teste",
        "LLM_TIMEOUT": "60.0",
        "LLM_TEMPERATURE": "0.5",
        "LLM_MAX_TOKENS": "2000"
    }, clear=True)
    def test_parametros_personalizados(self):
        parametros = carregar_parametros()

        self.assertEqual(parametros["modelo"], "modelo-teste")
        self.assertEqual(parametros["timeout"], 60.0)
        self.assertEqual(parametros["temperatura"], 0.5)
        self.assertEqual(parametros["max_tokens"], 2000)

    @patch.dict(os.environ, {"LLM_MODEL": "   "}, clear=True)
    def test_modelo_vazio(self):
        with self.assertRaises(ErroConfiguracao):
            carregar_parametros()

    @patch.dict(os.environ, {"LLM_TIMEOUT": "-10"}, clear=True)
    def test_timeout_invalido(self):
        with self.assertRaises(ErroConfiguracao):
            carregar_parametros()

    @patch.dict(os.environ, {"LLM_TEMPERATURE": "3.0"}, clear=True)
    def test_temperatura_invalida(self):
        with self.assertRaises(ErroConfiguracao):
            carregar_parametros()

    @patch.dict(os.environ, {"LLM_MAX_TOKENS": "0"}, clear=True)
    def test_limite_tokens_invalido(self):
        with self.assertRaises(ErroConfiguracao):
            carregar_parametros()

    @patch.dict(os.environ, {"LLM_TIMEOUT": "abc"}, clear=True)
    def test_parametro_nao_numerico(self):
        with self.assertRaises(ErroConfiguracao):
            carregar_parametros()

    @patch.dict(os.environ, {
        "GROQ_API_KEY": "chave_ficticia",
        "LLM_TIMEOUT": "-10"
    }, clear=True)
    @patch("llm_service.Groq")
    def test_configuracao_invalida_sem_chamada_api(self, mock_groq):
        resultado = analisar_resumo("Teste")

        self.assertTrue(
            resultado.startswith("ERRO: Configuracao da LLM invalida.")
        )

        mock_groq.assert_not_called()


if __name__ == "__main__":
    unittest.main()
