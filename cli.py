import argparse
from bot.orders import place_order
from bot.validators import validate_input
from bot.logging_config import setup_logger

setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    validate_input(args.symbol, args.side, args.type, args.quantity, args.price)

    print("\n📌 Order Request:")
    print(vars(args))

    response = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("\n📊 Order Response:")
    print(f"Order ID: {response.get('orderId')}")
    print(f"Status: {response.get('status')}")
    print(f"Executed Qty: {response.get('executedQty')}")
    print(f"Avg Price: {response.get('avgPrice')}")
    print(f"Message: {response.get('message')}")

    if response.get("status") == "FAILED":
        print("\n⚠️ Order simulated due to API issue")
    else:
        print("\n✅ Order placed successfully")

except Exception as e:
    print(f"\n❌ Error: {e}")