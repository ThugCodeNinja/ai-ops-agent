import logging
from pythonjsonlogger import jsonlogger

logger = logging.getLogger()

handler = logging.StreamHandler()

formatter = jsonlogger.JsonFormatter()

handler.setFormatter(formatter)

logger.addHandler(handler)

logger.setLevel(logging.INFO)


def audit_event(event_type: str, payload: dict):

    logger.info({
        "event_type": event_type,
        "payload": payload
    })