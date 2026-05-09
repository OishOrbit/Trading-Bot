from binance.exceptions import BinanceAPIException
from requests.exceptions import RequestException


class OrderManager:
    def __init__(self, client, logger):
        self.client = client
        self.logger = logger

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None
    ):
        try:
            self.logger.info(
                f"Creating order | "
                f"symbol={symbol} "
                f"side={side} "
                f"type={order_type} "
                f"quantity={quantity} "
                f"price={price}"
            )

            params = {
                "symbol": symbol.upper(),
                "side": side,
                "type": order_type,
                "quantity": quantity
            }

            if order_type == "LIMIT":
                params["price"] = price
                params["timeInForce"] = "GTC"

            response = self.client.futures_create_order(**params)

            self.logger.info(f"Order response: {response}")

            return response

        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e}")
            raise

        except RequestException as e:
            self.logger.error(f"Network Error: {e}")
            raise

        except Exception as e:
            self.logger.error(f"Unexpected Error: {e}")
            raise