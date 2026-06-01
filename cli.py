import argparse

from bot.orders import OrderManager
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price", required=False)

    args = parser.parse_args()

    try:
        symbol = args.symbol.upper()
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price)

        if order_type == "LIMIT" and price is None:
            raise ValueError(
                "Price is required for LIMIT orders"
            )

        print("\nORDER REQUEST")
        print("-" * 40)
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Type       : {order_type}")
        print(f"Quantity   : {quantity}")
        print(f"Price      : {price}")

        manager = OrderManager()

        response = manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        print("\nORDER RESPONSE")
        print("-" * 40)
        print(f"Order ID   : {response.get('orderId')}")
        print(f"Status     : {response.get('status')}")
        print(f"ExecutedQty: {response.get('executedQty')}")
        print(f"Avg Price  : {response.get('avgPrice')}")

        print("\nSUCCESS: Order placed successfully")

    except Exception as e:
        print(f"\nFAILED: {e}")


if __name__ == "__main__":
    main()