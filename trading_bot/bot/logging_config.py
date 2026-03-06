import logging
import os


def configure_logging() -> logging.Logger:
    logger = logging.getLogger("trading_bot")
    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)
    log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, "trading_bot.log")
    fh = logging.FileHandler(log_path, encoding="utf-8")
    fmt = logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s %(message)s"
    )
    fh.setFormatter(fmt)
    logger.addHandler(fh)
    return logger

