from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


def _env_bool(name: str, default: bool = True) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() not in {"0", "false", "no", "off"}


@dataclass
class KISConfig:
    """Configuration for the KIS-compatible trading system.

    mock=True is the safe default. It keeps the project runnable without a real
    Korea Investment Securities account, while preserving the same API structure
    used by the real service: approval key -> WebSocket subscription -> parser -> strategy.
    """

    app_key: str = os.getenv("KIS_APP_KEY", "")
    app_secret: str = os.getenv("KIS_APP_SECRET", "")
    account_no: str = os.getenv("KIS_ACCOUNT_NO", "")
    paper: bool = _env_bool("KIS_PAPER", True)
    mock: bool = _env_bool("KIS_MOCK", True)

    @property
    def rest_base_url(self) -> str:
        return (
            "https://openapivts.koreainvestment.com:29443"
            if self.paper
            else "https://openapi.koreainvestment.com:9443"
        )

    @property
    def websocket_url(self) -> str:
        return "ws://ops.koreainvestment.com:31000" if self.paper else "ws://ops.koreainvestment.com:21000"

    def ready_for_live(self) -> bool:
        return bool(self.app_key and self.app_secret and not self.mock)
