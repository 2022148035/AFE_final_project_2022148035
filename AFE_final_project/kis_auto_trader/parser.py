from .models import MarketTick


def parse_pipe_message(message: str) -> list[str]:
    if not isinstance(message, str):
        raise TypeError("message must be a string")
    return message.split("|")


def safe_float(value: str, default: float = 0.0) -> float:
    try:
        return float(str(value).strip())
    except (TypeError, ValueError):
        return default


def parse_kis_realtime_tick(message: str, symbol_hint: str = "UNKNOWN") -> MarketTick:
    """Parse a KIS-style pipe/caret realtime message into a simple tick.

    KIS realtime payloads differ by TR ID. This parser is intentionally defensive:
    it extracts the TR ID and then searches for the first reasonable price-like field.
    """

    parts = parse_pipe_message(message)
    symbol = symbol_hint
    payload = message
    if len(parts) >= 4:
        symbol = parts[1] or symbol_hint
        payload = parts[3]

    fields = payload.split("^")
    # Common KIS realtime messages start with: contract_code ^ time ^ price ^ ...
    # Some products have slightly different layouts, so we keep a safe fallback.
    timestamp = fields[1] if len(fields) > 1 else ""
    price = safe_float(fields[2], 0.0) if len(fields) > 2 else 0.0
    if price <= 0:
        for item in fields[2:]:
            value = safe_float(item, default=float("nan"))
            if value == value and value > 0:
                price = value
                break
    volume = safe_float(fields[3], 0.0) if len(fields) > 3 else 0.0
    return MarketTick(symbol=symbol, price=price, timestamp=timestamp, volume=volume, raw=message)
