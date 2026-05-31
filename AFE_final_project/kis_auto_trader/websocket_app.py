import threading
import time
import websocket
from .config import KISConfig
from .kis_client import KISClient
from .parser import parse_kis_realtime_tick


DEFAULT_SUBSCRIPTIONS = [
    ("H0IFASP0", "101V09"),  # KOSPI200 futures quote example
    ("H0IOASP0", "201V09370"),  # option quote example
]


class KISWebSocketStreamer:
    """KIS-compatible WebSocket streamer.

    Live mode connects to the KIS WebSocket endpoint. Mock mode replays KIS-like
    messages so that parsing, strategy, and backtest logic can be demonstrated even
    without a securities account.
    """

    def __init__(self, subscriptions: list[tuple[str, str]] | None = None, config: KISConfig | None = None):
        self.config = config or KISConfig()
        self.client = KISClient(self.config)
        self.subscriptions = subscriptions or DEFAULT_SUBSCRIPTIONS
        self.messages: list[str] = []
        self.ticks = []
        self.ws = None

    def on_open(self, ws):
        for tr_id, tr_key in self.subscriptions:
            ws.send(self.client.build_subscribe_message(tr_id, tr_key))
            time.sleep(0.05)

    def on_message(self, ws, message):
        if isinstance(message, bytes):
            message = message.decode("utf-8", errors="ignore")
        if "PINGPONG" in message:
            ws.send(message)
            return
        self.messages.append(message)
        self.ticks.append(parse_kis_realtime_tick(message))

    def run_forever(self):
        if self.config.mock:
            self.run_mock_stream()
            return
        self.client.get_approval_key()
        self.ws = websocket.WebSocketApp(
            self.config.websocket_url,
            on_open=self.on_open,
            on_message=self.on_message,
        )
        self.ws.run_forever()

    def run_background(self) -> threading.Thread:
        thread = threading.Thread(target=self.run_forever, daemon=True)
        thread.start()
        return thread

    def run_mock_stream(self, delay: float = 0.01) -> list:
        mock_messages = [
            "0|H0IFASP0|001|101V09^090100^363.50^15",
            "0|H0IOASP0|001|201V09370^090101^5.20^8",
            "0|H0IOASP0|001|301V09370^090102^1.30^7",
        ]
        for msg in mock_messages:
            self.on_message(_MockWebSocket(), msg)
            time.sleep(delay)
        return self.ticks


class _MockWebSocket:
    def __init__(self):
        self.sent: list[str] = []

    def send(self, message: str) -> None:
        self.sent.append(message)
