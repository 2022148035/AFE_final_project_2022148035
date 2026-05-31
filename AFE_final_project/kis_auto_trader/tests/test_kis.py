import json
from kis_auto_trader.config import KISConfig
from kis_auto_trader.kis_client import KISClient
from kis_auto_trader.parser import parse_pipe_message, parse_kis_realtime_tick
from kis_auto_trader.strategy import put_call_parity_value, PutCallParityStrategy
from kis_auto_trader.models import OptionSnapshot, Portfolio
from kis_auto_trader.websocket_app import KISWebSocketStreamer


def test_parse_pipe_message():
    assert parse_pipe_message("0|H0IFASP0|001|101V09^112233^363.70")[:3] == ["0", "H0IFASP0", "001"]


def test_parse_realtime_tick():
    tick = parse_kis_realtime_tick("0|H0IFASP0|001|101V09^112233^363.70^15")
    assert tick.symbol == "H0IFASP0"
    assert tick.price > 0


def test_mock_approval_and_subscription_message():
    client = KISClient(KISConfig(mock=True))
    assert client.get_approval_key().startswith("MOCK")
    payload = json.loads(client.build_subscribe_message("H0IFASP0", "101V09"))
    assert payload["header"]["tr_type"] == "1"
    assert payload["body"]["input"]["tr_id"] == "H0IFASP0"


def test_mock_websocket_stream():
    streamer = KISWebSocketStreamer(config=KISConfig(mock=True))
    ticks = streamer.run_mock_stream(delay=0)
    assert len(ticks) == 3
    assert ticks[0].symbol == "H0IFASP0"


def test_put_call_parity_value():
    diff = put_call_parity_value(futures=363.5, call=5.0, put=1.0, strike=360.0)
    assert round(diff, 2) == 0.50


def test_strategy_signal_and_orders():
    strategy = PutCallParityStrategy(threshold=0.4)
    snapshot = OptionSnapshot(futures=363.5, call=5.0, put=1.0, strike=360.0)
    signal = strategy.evaluate(snapshot)
    assert signal.action == "SELL_CALL_BUY_PUT_BUY_FUTURES"
    orders = strategy.make_simulated_orders(signal, snapshot)
    assert len(orders) == 3
    portfolio = Portfolio()
    for order in orders:
        portfolio.apply_order(order)
    assert portfolio.positions["KOSPI200_CALL"] == -1
