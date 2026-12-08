import logging

logger = logging.getLogger()
logger.setLevel(logging.DEBUG)

handler = logging.StreamHandler()
handler.setLevel(logging.DEBUG)
handler.setFormatter(
    logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s: %(message)s"
    )
)
logger.addHandler(handler)

logger.debug("Начинаю создавать заказ")
logger.info("Заказ создан")
logger.warning("API создания заказа недоступен, пытаюсь ещё раз...")
logger.error("API создания заказа совсем недоступен, 3 попытки не помогли")