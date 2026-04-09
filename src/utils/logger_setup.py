import logging
from utils.config_loader import get_config

def get_logger(file, level, name):
    logger = logging.getLogger(name)

    if logger.handlers:
        logger.info("Logger already exists. Skipping setup.")
        return logger
    
    formatter = logging.Formatter(fmt = '%(asctime)s - %(levelname)s - %(module)s - %(funcName)s - %(lineno)s - %(message)s',
                                  datefmt='%Y-%m-%d_%H:%M:%S')
    handler = logging.FileHandler(file, mode='a')
    handler.setLevel(level)
    handler.setFormatter(formatter)

    logger.addHandler(handler)
    logger.setLevel(level)
    logger.propagate = False

    return logger


all_config = get_config("configs/general_config.toml")
logger_config = all_config["logger"]

logger = get_logger(logger_config['file_name'], logger_config['logging_level'], 'agent')