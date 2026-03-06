from typing import Optional


def validate_symbol(symbol: str) -> str:
    s = symbol.strip().upper()
    if not s or not s.isalnum():
        raise ValueError("Invalid symbol")
    return s


def validate_side(side: str) -> str:
    s = side.strip().upper()
    if s not in {"BUY", "SELL"}:
        raise ValueError("Side must be BUY or SELL")
    return s


def validate_type(order_type: str) -> str:
    t = order_type.strip().upper()
    if t not in {"MARKET", "LIMIT"}:
        raise ValueError("Order type must be MARKET or LIMIT")
    return t


def validate_quantity(quantity: float) -> float:
    try:
        q = float(quantity)
    except Exception:
        raise ValueError("Quantity must be a number")
    if q <= 0:
        raise ValueError("Quantity must be positive")
    return q


def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    if order_type.upper() == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT")
        try:
            p = float(price)
        except Exception:
            raise ValueError("Price must be a number")
        if p <= 0:
            raise ValueError("Price must be positive")
        return p
    return None

