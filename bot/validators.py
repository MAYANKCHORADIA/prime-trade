"""
Input validators for trade order parameters.
"""

from typing import Optional, Tuple

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> Tuple[bool, str]:
    """Validate trade order parameters before submission.

    Args:
        symbol:     Trading pair symbol (e.g. "BTCUSDT").
        side:       Order side – must be 'BUY' or 'SELL' (case-insensitive).
        order_type: Order type – must be 'MARKET' or 'LIMIT' (case-insensitive).
        quantity:   Order quantity – must be strictly greater than 0.
        price:      Order price – required and must be > 0 when order_type is 'LIMIT'.

    Returns:
        (is_valid, error_message): (True, "Valid") when all checks pass,
        otherwise (False, "<reason>").
    """
    # --- side ---
    if side.upper() not in VALID_SIDES:
        return False, f"Invalid side '{side}'. Must be one of {VALID_SIDES}."

    # --- order_type ---
    if order_type.upper() not in VALID_ORDER_TYPES:
        return False, f"Invalid order_type '{order_type}'. Must be one of {VALID_ORDER_TYPES}."

    # --- quantity ---
    if quantity <= 0:
        return False, f"Quantity must be strictly greater than 0, got {quantity}."

    # --- price (required for LIMIT orders) ---
    if order_type.upper() == "LIMIT":
        if price is None:
            return False, "Price is required for LIMIT orders."
        if price <= 0:
            return False, f"Price must be strictly greater than 0 for LIMIT orders, got {price}."

    return True, "Valid"
