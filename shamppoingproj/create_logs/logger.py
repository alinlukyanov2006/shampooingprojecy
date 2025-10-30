import logging
import os
from dotenv import load_dotenv

load_dotenv()

def _ensure_dir(path: str) -> None:
    if not os.path.isdir(path):
        os.makedirs(path, exist_ok=True)

class Logger:
    @staticmethod
    def get(name: str) -> logging.Logger:
        logger = logging.getLogger(name)
        if logger.handlers:
            return logger

        log_dir = os.getenv("LOG_DIR") or "logs"
        _ensure_dir(log_dir)

        logger.setLevel(logging.DEBUG)

        file_path = os.path.join(log_dir, "app.log")
        file_handler = logging.FileHandler(file_path, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)

        fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
        file_handler.setFormatter(fmt)

        logger.addHandler(file_handler)
        logger.propagate = False
        return logger
