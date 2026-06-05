"""
Order placement for Binance USDT-M Futures (Testnet).
"""

from typing import Optional, Dict, Any

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.logging_config import logger


def place_order(
    client: Client,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> Optional[Dict[str, Any]]:
    """Place a USDT-M futures order on the Binance Testnet.

    Args:
        client:     An authenticated ``binance.client.Client`` instance.
        symbol:     Trading pair symbol (e.g. ``"BTCUSDT"``).
        side:       ``"BUY"`` or ``"SELL"``.
        order_type: ``"MARKET"`` or ``"LIMIT"``.
        quantity:   Order quantity.
        price:      Required for ``LIMIT`` orders; ignored for ``MARKET``.

    Returns:
        The API response dictionary on success, or ``None`` on failure.
    """
    logger.info(
        "Placing order — symbol=%s  side=%s  type=%s  qty=%s  price=%s",
        symbol, side, order_type, quantity, price,
    )

    # ── Build parameters ──────────────────────────────────────────────
    params: Dict[str, Any] = {
        "symbol": symbol,
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    # ── Execute ───────────────────────────────────────────────────────
    try:
        response = client.futures_create_order(**params)

        logger.info(
            "Order placed successfully — orderId=%s  status=%s  executedQty=%s  avgPrice=%s",
            response.get("orderId"),
            response.get("status"),
            response.get("executedQty"),
            response.get("avgPrice", "N/A"),
        )

        return response

    except BinanceAPIException as e:
        logger.error("Binance API rejected the order — code=%s  msg=%s", e.code, e.message)
        return None

    except BinanceRequestException as e:
        logger.error("Network / request error while placing order — %s", e)
        return None

    except Exception as e:
        logger.error("Unexpected error while placing order — %s", e, exc_info=True)
        return None
