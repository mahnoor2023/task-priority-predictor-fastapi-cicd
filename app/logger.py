import json
import logging
import os


def get_logger() -> logging.Logger:
    logger = logging.getLogger("assignment_api")
    if logger.handlers:
        return logger

    level_name = os.getenv("LOG_LEVEL", "INFO").upper()
    logger.setLevel(getattr(logging, level_name, logging.INFO))

    handler = logging.StreamHandler()

    class SimpleFormatter(logging.Formatter):
        def format(self, record: logging.LogRecord) -> str:
            if os.getenv("LOG_FORMAT", "text") == "json":
                payload = {
                    "time": self.formatTime(record),
                    "level": record.levelname,
                    "message": record.getMessage(),
                }
                return json.dumps(payload)
            return f"{self.formatTime(record)} | {record.levelname} | {record.getMessage()}"

    handler.setFormatter(SimpleFormatter())
    logger.addHandler(handler)
    return logger
