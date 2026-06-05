"""
CLI entry point for the Binance Futures Testnet Trading Bot.

Usage examples:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
    python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.5 --price 2000.0
"""

import sys
import argparse

from bot.logging_config import logger
from bot.validators import validate_inputs
from bot.client import get_binance_client
from bot.orders import place_order


def parse_args() -> argparse.Namespace:
    """Define and parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Place a USDT-M futures order on the Binance Testnet.",
    )

    parser.add_argument(
        "--symbol",
        type=str,
        required=True,
        help="Trading pair symbol, e.g. BTCUSDT",
    )
    parser.add_argument(
        "--side",
        type=str,
        required=True,
        help="Order side: BUY or SELL",
    )
    parser.add_argument(
        "--type",
        type=str,
        required=True,
        dest="order_type",
        help="Order type: MARKET or LIMIT",
    )
    parser.add_argument(
        "--quantity",
        type=float,
        required=True,
        help="Order quantity (must be > 0)",
    )
    parser.add_argument(
        "--price",
        type=float,
        default=None,
        help="Order price (required for LIMIT orders)",
    )

    return parser.parse_args()


def main() -> None:
    """Parse arguments, validate, initialise client, and place the order."""
    args = parse_args()

    # ── Validate inputs ───────────────────────────────────────────────
    is_valid, message = validate_inputs(
        symbol=args.symbol,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        price=args.price,
    )

    if not is_valid:
        logger.error("Validation failed — %s", message)
        sys.exit(1)

    logger.info("Inputs validated successfully.")

    # ── Initialise Binance client ─────────────────────────────────────
    client = get_binance_client()

    # ── Place order ───────────────────────────────────────────────────
    response = place_order(
        client=client,
        symbol=args.symbol,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        price=args.price,
    )

    if response is None:
        logger.error("Order placement failed. Check the logs above for details.")
        sys.exit(1)

    logger.info("Done.")


if __name__ == "__main__":
    main()
