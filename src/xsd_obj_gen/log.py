import logging
import os
from datetime import datetime
from typing import Literal
from zoneinfo import ZoneInfo

# i.e. CRITICAL, ERROR, WARNING, INFO, DEBUG, and NOTSET, respectively.
LogLevel = Literal[50, 40, 30, 20, 10, 0]


def configure_logging(lvl: LogLevel) -> logging.Logger:
    """
    Configures root logger to propagate settings to child loggers in other modules.

    Returns:
        logging.Logger: The configured root logger.
    """

    logger: logging.Logger = logging.getLogger()
    logger.setLevel(lvl)

    # Avoid duplicate handlers if configure() is called multiple times.
    if not logger.handlers:
        formatter = logging.Formatter(
            fmt="%(asctime)s - %(name)s::%(funcname)s() - %(levelname)s - %(message)s",
            datefmt="%d-%m-%Y %H:%M:%S",
        )

        console_handler = logging.StreamHandler()

        file_handler = logging.FileHandler(
            f"{os.environ['LOGS_DIR']}/xsd_obj_gen_{datetime.now(tz=ZoneInfo('America/New_York')).strftime('%Y%m%d_%H%M%S')}.log"
        )

        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger
