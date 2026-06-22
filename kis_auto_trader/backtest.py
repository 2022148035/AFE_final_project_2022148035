from .models import OptionSnapshot, Portfolio
from .strategy import PutCallParityStrategy


def sample_snapshots() -> list[OptionSnapshot]:
    return [
        OptionSnapshot(futures=363.5, call=5.2, put=1.3, strike=360.0, timestamp="09:01:00"),
        OptionSnapshot(futures=363.6, call=3.9, put=0.4, strike=360.0, timestamp="09:02:00"),
        OptionSnapshot(futures=363.4, call=4.0, put=0.6, strike=360.0, timestamp="09:03:00"),
        OptionSnapshot(futures=363.7, call=4.9, put=1.4, strike=360.0, timestamp="09:04:00"),
    ]


def run_sample_backtest() -> list[dict]:
    strategy = PutCallParityStrategy(threshold=0.4)
    portfolio = Portfolio()
    rows = []

    for snap in sample_snapshots():
        sig = strategy.evaluate(snap)
        orders = strategy.make_simulated_orders(sig, snap)
        for order in orders:
            portfolio.apply_order(order)
        rows.append(
            {
                "time": snap.timestamp,
                "signal": sig.action,
                "diff": round(sig.value, 4),
                "orders": len(orders),
                "cash": round(portfolio.cash, 2),
                "positions": dict(portfolio.positions),
                "reason": sig.reason,
            }
        )
    return rows


if __name__ == "__main__":
    for row in run_sample_backtest():
        print(row)
