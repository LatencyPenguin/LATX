import logging
import sys
from typing import Any

_LOGGER = None


def get_logger() -> logging.Logger:
    global _LOGGER
    if _LOGGER is not None:
        return _LOGGER

    logger = logging.getLogger("latency_penguin")
    logger.setLevel(logging.INFO)

    handler = logging.StreamHandler(sys.stdout)
    fmt = "[%(asctime)s] [%(levelname)s] %(message)s"
    handler.setFormatter(logging.Formatter(fmt))
    logger.addHandler(handler)

    _LOGGER = logger
    return logger


def log(level: str, msg: str, **extra: Any) -> None:
    logger = get_logger()
    if extra:
        msg = f"{msg} | " + " ".join(f"{k}={v}" for k, v in extra.items())
    level = level.lower()
    if level == "debug":
        logger.debug(msg)
    elif level == "warning":
        logger.warning(msg)
    elif level == "error":
        logger.error(msg)
    else:
        logger.info(msg)
