import logging

from gamecointracker.config import Environment, get_settings
from gamecointracker.common import configure_logging

logger = logging.getLogger(__name__)

def main() -> None:
    settings = get_settings()
    level = getattr(logging, settings.log_level.value)
    configure_logging(level)

    logger.info(
        "Application '%s' started in '%s' environment.",
        settings.app_name,
        settings.environment.value,
    )

    logger.debug("Ambiente da aplicação: %s - Estado do debug: %s - Nível de log: %s",
                  settings.environment.value, 
                  settings.debug, 
                  settings.log_level.value)
    
    if settings.environment is Environment.PRODUCTION and settings.debug:
        logger.warning("Modo de depuração está ativado em produção. Isso pode expor informações sensíveis e afetar o desempenho.")