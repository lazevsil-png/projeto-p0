
import os

from dotenv import load_dotenv
from groq import Groq, APIStatusError, APIConnectionError, APITimeoutError

load_dotenv()


class ErroConfiguracao(ValueError):
    pass


def carregar_parametros():
    modelo = os.getenv("LLM_MODEL", "openai/gpt-oss-20b").strip()

    try:
        timeout = float(os.getenv("LLM_TIMEOUT", "30.0"))
        temperatura = float(os.getenv("LLM_TEMPERATURE", "0.2"))
        max_tokens = int(os.getenv("LLM_MAX_TOKENS", "1500"))

    except (ValueError, TypeError):
        raise ErroConfiguracao("Parametros numericos invalidos.") from None

    if not modelo:
        raise ErroConfiguracao("Modelo da LLM nao informado.")

    if not 0 < timeout < float("inf"):
        raise ErroConfiguracao("Timeout deve ser positivo e finito.")

    if not 0 <= temperatura <= 2:
        raise ErroConfiguracao("Temperatura deve estar entre 0 e 2.")

    if max_tokens <= 0:
        raise ErroConfiguracao("Limite de tokens deve ser positivo.")

    return {
        "modelo": modelo,
        "timeout": timeout,
        "temperatura": temperatura,
        "max_tokens": max_tokens
    }


def carregar_configuracao():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key or not api_key.strip():
        return None

    return api_key.strip()


def consultar_llm(prompt, api_key):
    parametros = carregar_parametros()

    client = Groq(
        api_key=api_key,
        timeout=parametros["timeout"]
    )

    return client.chat.completions.create(
        model=parametros["modelo"],
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=parametros["temperatura"],
        max_completion_tokens=parametros["max_tokens"]
    )


def extrair_resposta(resposta):
    try:
        texto = resposta.choices[0].message.content

    except (AttributeError, IndexError, TypeError):
        return "ERRO: A LLM retornou uma resposta em formato inesperado."

    if texto is None:
        return "ERRO: A LLM retornou uma resposta vazia."

    if not isinstance(texto, str):
        return "ERRO: A LLM retornou uma resposta em formato inesperado."

    if not texto.strip():
        return "ERRO: A LLM retornou uma resposta vazia."

    return texto


def analisar_resumo(prompt):
    api_key = carregar_configuracao()

    if not api_key:
        return "ERRO: Chave da API nao configurada."

    try:
        resposta = consultar_llm(prompt, api_key)
        return extrair_resposta(resposta)

    except ErroConfiguracao as erro:
        return f"ERRO: Configuracao da LLM invalida. {erro}"

    except APIStatusError as erro:
        if erro.status_code in (500, 502, 503, 504):
            return "ERRO: Servico temporariamente indisponivel."

        if erro.status_code == 429:
            return "ERRO: Limite de requisicoes atingido."

        if erro.status_code in (401, 403):
            return "ERRO: Problema de autenticacao ou permissao."

        return f"ERRO: Falha na API (codigo {erro.status_code})."

    except APITimeoutError:
        return "ERRO: Tempo limite de resposta da API excedido."

    except APIConnectionError:
        return "ERRO: Falha de conexao com a API."

    except Exception:
        return "ERRO: Falha inesperada na comunicacao."
