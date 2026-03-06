import os
import time
import hmac
import hashlib
import logging
import urllib.parse
from typing import Any, Dict, Optional

import requests


class BinanceFuturesClient:
    def __init__(
        self,
        api_key: str,
        api_secret: str,
        base_url: str = "https://testnet.binancefuture.com",
        recv_window: int = 5000,
        timeout: int = 10,
    ) -> None:
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url.rstrip("/")
        self.recv_window = recv_window
        self.timeout = timeout
        self.session = requests.Session()

    def _timestamp(self) -> int:
        return int(time.time() * 1000)

    def _sign(self, params: Dict[str, Any]) -> str:
        query = urllib.parse.urlencode(params, doseq=True)
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()

    def _headers(self) -> Dict[str, str]:
        return {"X-MBX-APIKEY": self.api_key}

    def _request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        signed: bool = True,
    ) -> Dict[str, Any]:
        params = params.copy() if params else {}
        if signed:
            params["timestamp"] = self._timestamp()
            params["recvWindow"] = self.recv_window
            params["signature"] = self._sign(params)

        url = f"{self.base_url}{path}"
        logging.getLogger("trading_bot").info(
            "api_request method=%s url=%s params=%s", method, url, params
        )
        try:
            if method.upper() == "GET":
                resp = self.session.get(
                    url, params=params, headers=self._headers(), timeout=self.timeout
                )
            else:
                resp = self.session.post(
                    url, params=params, headers=self._headers(), timeout=self.timeout
                )
        except requests.RequestException as e:
            logging.getLogger("trading_bot").error("network_error %s", str(e))
            raise RuntimeError("Network error") from e

        text = resp.text
        logging.getLogger("trading_bot").info(
            "api_response status=%s body=%s", resp.status_code, text
        )
        if not (200 <= resp.status_code < 300):
            try:
                payload = resp.json()
            except Exception:
                payload = {"message": text}
            raise RuntimeError(f"API error ({resp.status_code}): {payload}")
        try:
            return resp.json()
        except Exception as e:
            logging.getLogger("trading_bot").error("json_parse_error %s", str(e))
            raise RuntimeError("Invalid JSON response") from e

    def place_order(
        self,
        symbol: str,
        side: str,
        type_: str,
        quantity: float,
        price: Optional[float] = None,
        time_in_force: str = "GTC",
    ) -> Dict[str, Any]:
        params: Dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": type_,
            "quantity": quantity,
            "newOrderRespType": "RESULT",
        }
        if type_.upper() == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            params["price"] = price
            params["timeInForce"] = time_in_force
        return self._request("POST", "/fapi/v1/order", params, signed=True)

    def get_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        params = {"symbol": symbol, "orderId": order_id}
        return self._request("GET", "/fapi/v1/order", params, signed=True)


def from_env() -> "BinanceFuturesClient":
    key = os.getenv("BINANCE_API_KEY")
    secret = os.getenv("BINANCE_API_SECRET")
    base_url = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")
    if not key or not secret:
        raise RuntimeError("Missing BINANCE_API_KEY or BINANCE_API_SECRET")
    return BinanceFuturesClient(key, secret, base_url=base_url)
