from .models import OptionSnapshot, Signal, Order


def put_call_parity_value(futures: float, call: float, put: float, strike: float) -> float:
    """Return deviation from C - P = F - K.

    Positive value means the call-put side is expensive relative to futures-strike.
    Negative value means it is cheap. A trading system can monitor this difference
    and create simulated hedge orders when the deviation exceeds a threshold.
    """

    return (call - put) - (futures - strike)


class PutCallParityStrategy:
    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold

    def evaluate(self, snapshot: OptionSnapshot) -> Signal:
        if None in (snapshot.futures, snapshot.call, snapshot.put, snapshot.strike):
            return Signal.hold("waiting for futures/call/put/strike")
        diff = put_call_parity_value(snapshot.futures, snapshot.call, snapshot.put, snapshot.strike)
        if diff > self.threshold:
            return Signal("SELL_CALL_BUY_PUT_BUY_FUTURES", "call-put side is expensive", diff, snapshot.timestamp)
        if diff < -self.threshold:
            return Signal("BUY_CALL_SELL_PUT_SELL_FUTURES", "call-put side is cheap", diff, snapshot.timestamp)
        return Signal("HOLD", "within threshold", diff, snapshot.timestamp)

    def make_simulated_orders(self, signal: Signal, snapshot: OptionSnapshot) -> list[Order]:
        """Convert a signal into safe simulated orders.

        This function intentionally does not call a real order endpoint. It demonstrates
        the auto-trading decision layer while keeping the course project safe.
        """

        if signal.action == "HOLD":
            return []
        if None in (snapshot.futures, snapshot.call, snapshot.put):
            return []

        if signal.action == "SELL_CALL_BUY_PUT_BUY_FUTURES":
            return [
                Order("KOSPI200_CALL", "SELL", 1, snapshot.call),
                Order("KOSPI200_PUT", "BUY", 1, snapshot.put),
                Order("KOSPI200_FUTURES", "BUY", 1, snapshot.futures),
            ]
        return [
            Order("KOSPI200_CALL", "BUY", 1, snapshot.call),
            Order("KOSPI200_PUT", "SELL", 1, snapshot.put),
            Order("KOSPI200_FUTURES", "SELL", 1, snapshot.futures),
        ]
