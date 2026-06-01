from bot.client import BinanceFuturesClient
from bot.logging_config import setup_logger


logger = setup_logger()


class OrderManager:
    def __init__(self):
        self.client = BinanceFuturesClient().get_client()

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None
    ):
        try:
            logger.info(
                f"Request -> symbol={symbol}, side={side}, "
                f"type={order_type}, quantity={quantity}, price={price}"
            )

            if order_type == "MARKET":
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=quantity
                )

            elif order_type == "LIMIT":
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="LIMIT",
                    quantity=quantity,
                    price=price,
                    timeInForce="GTC"
                )

            logger.info(f"Response -> {response}")

            return response

        except Exception as e:
            logger.error(str(e))
            raise