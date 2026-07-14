import logging.config
from pathlib import Path


def setup_logger(name: str = __name__) -> logging.Logger:
    config_path = Path(__file__).parent.parent.parent / "logging.ini"
    if config_path.exists():
        logging.config.fileConfig(str(config_path), disable_existing_loggers=False)
    return logging.getLogger(name)
