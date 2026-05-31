from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class MarketTick:
    symbol: str
    price: float
    timestamp: str = ""
    volume: float = 0.0
    raw: str = ""


@dataclass
class OptionSnapshot:
    futures: float | None = None
    call: float | None = None
    put: float | None = None
    strike: float | None = None
    timestamp: str = ""


@dataclass
class Signal:
    action: str
    reason: str
    value: float = 0.0
    timestamp: str = ""

    @staticmethod
    def hold(reason: str = "no signal") -> "Signal":
        return Signal("HOLD", reason, 0.0, datetime.now().isoformat(timespec="seconds"))


@dataclass
class Order:
    symbol: str
    side: str
    quantity: int
    price: float
    status: str = "SIMULATED"
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))


@dataclass
class Portfolio:
    cash: float = 10_000_000.0
    positions: dict[str, int] = field(default_factory=dict)
    orders: list[Order] = field(default_factory=list)

    def apply_order(self, order: Order) -> None:
        signed_qty = order.quantity if order.side.upper() == "BUY" else -order.quantity
        self.positions[order.symbol] = self.positions.get(order.symbol, 0) + signed_qty
        cash_change = order.price * order.quantity
        self.cash += -cash_change if order.side.upper() == "BUY" else cash_change
        self.orders.append(order)
