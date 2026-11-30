
import logging

from prompt_sciscreen import criar_prompt
from llm_service import analisar_resumo


logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger("sciscreen")
logger.setLevel(logging.INFO)


print("================================")
print("  SciScreen - Triagem Cientifica")
print("================================")

logger.info("Aplicacao iniciada.")

objetivo = input("\nObjetivo da revisao: ").strip()

criterios = input(
    "\nCriterios de inclusao e exclusao: "
).strip()

resumo = input("\nCole o abstract: ").strip()

if not objetivo or not criterios or not resumo:
    logger.warning("Validacao de entrada rejeitada.")
    print("\nERRO: Todos os campos sao obrigatorios.")

else:
    logger.info("Validacao de entrada concluida.")
    print("\nDados validados com sucesso!")

    prompt = criar_prompt(objetivo, criterios, resumo)

    print("\nAnalisando o abstract com GroqCloud...")
    print("Aguarde alguns instantes.\n")

    resultado = analisar_resumo(prompt)

    print("========== RESULTADO DA TRIAGEM ==========")
    print(resultado)
    print("==========================================")

logger.info("Aplicacao finalizada.")
