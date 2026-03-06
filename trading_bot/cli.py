import sys
from typing import Optional

import typer
from dotenv import load_dotenv

from bot.logging_config import configure_logging
from bot.client import from_env
from bot.orders import place_order, simulate_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_type,
    validate_quantity,
    validate_price,
)


def order(
    symbol: str = typer.Option(..., help="Trading pair, e.g., BTCUSDT"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: Optional[float] = typer.Option(None, help="Required for LIMIT"),
    simulate: bool = typer.Option(False, help="Simulate without API calls"),
):
    load_dotenv()
    logger = configure_logging()
    try:
        s = validate_symbol(symbol)
        sd = validate_side(side)
        ot = validate_type(order_type)
        q = validate_quantity(quantity)
        p = validate_price(price, ot)
    except Exception as e:
        logger.error("validation_error %s", str(e))
        typer.echo(f"Invalid input: {e}")
        raise typer.Exit(code=2)

    typer.echo("Order request")
    typer.echo(f"symbol={s} side={sd} type={ot} quantity={q} price={p or '-'}")

    if simulate:
        result = simulate_order(s, sd, ot, q, p)
    else:
        try:
            client = from_env()
        except Exception as e:
            logger.error("credentials_error %s", str(e))
            typer.echo("Missing or invalid API credentials")
            raise typer.Exit(code=2)
        try:
            result = place_order(client, s, sd, ot, q, p)
        except Exception as e:
            logger.error("order_error %s", str(e))
            typer.echo("Order failed")
            typer.echo(str(e))
            raise typer.Exit(code=1)

    req = result.get("request", {})
    det = result.get("details", {})
    order_id = req.get("orderId") or det.get("orderId")
    status = req.get("status") or det.get("status")
    executed_qty = det.get("executedQty") or req.get("executedQty")
    avg_price = det.get("avgPrice")

    typer.echo("Order response")
    typer.echo(f"orderId={order_id} status={status} executedQty={executed_qty} avgPrice={avg_price or '-'}")
    typer.echo("Success")


def main():
    typer.run(order)


if __name__ == "__main__":
    main()
