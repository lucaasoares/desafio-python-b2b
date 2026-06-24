import logging
import os
from typing import List, Dict

import requests
from dotenv import load_dotenv
from supabase import create_client, Client


# ==========================================================
# CONFIGURAÇÃO DE LOGS
# ==========================================================
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/app.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


# ==========================================================
# CARREGAR VARIÁVEIS DE AMBIENTE
# ==========================================================
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")

if not all([
    SUPABASE_URL,
    SUPABASE_KEY,
    ZAPI_INSTANCE_ID,
    ZAPI_TOKEN
]):
    raise ValueError(
        "Uma ou mais variáveis de ambiente não foram configuradas."
    )


# ==========================================================
# SUPABASE
# ==========================================================
def conectar_supabase() -> Client:
    """
    Cria e retorna uma conexão com o Supabase.
    """
    try:
        client = create_client(
            SUPABASE_URL,
            SUPABASE_KEY
        )

        logger.info(
            "Conexão com Supabase realizada com sucesso."
        )

        return client

    except Exception as error:
        logger.exception(
            "Erro ao conectar ao Supabase: %s",
            error
        )
        raise


def buscar_contatos(
    client: Client,
    limite: int = 3
) -> List[Dict]:
    """
    Busca até 3 contatos da tabela contatos.
    """
    try:
        response = (
            client.table("contatos")
            .select("*")
            .limit(limite)
            .execute()
        )

        contatos = response.data

        logger.info(
            "Foram encontrados %s contatos para processamento.",
            len(contatos)
        )

        return contatos

    except Exception as error:
        logger.exception(
            "Erro ao buscar contatos: %s",
            error
        )

        return []


# ==========================================================
# Z-API
# ==========================================================
def enviar_mensagem_whatsapp(
    telefone: str,
    nome: str
) -> bool:
    """
    Envia mensagem personalizada via Z-API.
    """

    mensagem = (
        f"Olá, {nome} tudo bem com você?"
    )

    url = (
        f"https://api.z-api.io/instances/"
        f"{ZAPI_INSTANCE_ID}/token/"
        f"{ZAPI_TOKEN}/send-text"
    )

    payload = {
        "phone": telefone,
        "message": mensagem
    }

    headers = {
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=30
        )

        if response.status_code == 200:
            logger.info(
                "Mensagem enviada com sucesso para %s (%s). Resposta: %s",
                nome,
                telefone,
                response.text
            )
            return True

        logger.error(
            "Erro da Z-API para %s (%s). Status: %s | Resposta: %s",
            nome,
            telefone,
            response.status_code,
            response.text
        )

        return False

    except requests.exceptions.RequestException as error:
        logger.exception(
            "Falha ao enviar mensagem para %s (%s): %s",
            nome,
            telefone,
            error
        )

        return False


# ==========================================================
# PROCESSAMENTO PRINCIPAL
# ==========================================================
def processar_contatos() -> None:
    """
    Fluxo principal:
    1. Conecta ao Supabase
    2. Busca até 3 contatos
    3. Envia mensagem personalizada
    """

    try:
        client = conectar_supabase()

        contatos = buscar_contatos(
            client=client,
            limite=3
        )

        if not contatos:
            logger.warning(
                "Nenhum contato encontrado para envio."
            )
            return

        for contato in contatos:
            nome = contato.get("nome")
            telefone = contato.get("telefone")

            if not nome or not telefone:
                logger.warning(
                    "Contato ignorado por dados incompletos: %s",
                    contato
                )
                continue

            enviar_mensagem_whatsapp(
                telefone=telefone,
                nome=nome
            )

    except Exception as error:
        logger.exception(
            "Erro durante o processamento: %s",
            error
        )


# ==========================================================
# ENTRYPOINT
# ==========================================================
if __name__ == "__main__":
    processar_contatos()