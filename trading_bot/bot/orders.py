from typing import Any, Dict, Optional

from .client import BinanceFuturesClient
import time
import logging


def place_order(
    client: BinanceFuturesClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> Dict[str, Any]:
    res = client.place_order(symbol, side, order_type, quantity, price)
    order_id = res.get("orderId")
    details: Dict[str, Any] = {}
    if order_id is not None:
        try:
            details = client.get_order(symbol, int(order_id))
        except Exception:
            details = {}
    return {"request": res, "details": details}


def simulate_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> Dict[str, Any]:
    now = int(time.time() * 1000)
    oid = int(now % 10_000_000)
    logging.getLogger("trading_bot").info(
        "simulated_request symbol=%s side=%s type=%s quantity=%s price=%s",
        symbol,
        side,
        order_type,
        quantity,
        price,
    )
    if order_type.upper() == "MARKET":
        req = {
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "status": "FILLED",
            "executedQty": str(quantity),
            "orderId": oid,
            "updateTime": now,
        }
        det = {"orderId": oid, "status": "FILLED", "executedQty": str(quantity), "avgPrice": "0"}
    else:
        req = {
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "status": "NEW",
            "executedQty": "0",
            "price": str(price or 0),
            "orderId": oid,
            "updateTime": now,
        }
        det = {"orderId": oid, "status": "NEW", "executedQty": "0", "avgPrice": None}
    logging.getLogger("trading_bot").info("simulated_response %s %s", req, det)
    return {"request": req, "details": det}
