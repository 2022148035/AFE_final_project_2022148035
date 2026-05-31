import json
import requests
from .config import KISConfig


class KISClient:
    """Small KIS Open API client.

    In live mode it requests a real approval key from KIS. In mock mode it returns
    a deterministic approval key so the whole trading pipeline can be tested without
    exposing credentials or sending orders.
    """

    def __init__(self, config: KISConfig | None = None, timeout: int = 10):
        self.config = config or KISConfig()
        self.timeout = timeout
        self.approval_key: str | None = None

    def get_approval_key(self) -> str:
        if self.config.mock:
            self.approval_key = "MOCK_APPROVAL_KEY_FOR_COURSE_PROJECT"
            return self.approval_key

        if not self.config.ready_for_live():
            raise RuntimeError("KIS_APP_KEY and KIS_APP_SECRET are required for real API access.")

        url = f"{self.config.rest_base_url}/oauth2/Approval"
        headers = {"content-type": "application/json"}
        body = {
            "grant_type": "client_credentials",
            "appkey": self.config.app_key,
            "secretkey": self.config.app_secret,
        }
        response = requests.post(url, headers=headers, data=json.dumps(body), timeout=self.timeout)
        response.raise_for_status()
        data = response.json()
        self.approval_key = data.get("approval_key")
        if not self.approval_key:
            raise RuntimeError(f"approval_key not found in response: {data}")
        return self.approval_key

    def build_subscribe_message(self, tr_id: str, tr_key: str) -> str:
        if not self.approval_key:
            self.get_approval_key()
        payload = {
            "header": {
                "approval_key": self.approval_key,
                "custtype": "P",
                "tr_type": "1",
                "content-type": "utf-8",
            },
            "body": {"input": {"tr_id": tr_id, "tr_key": tr_key}},
        }
        return json.dumps(payload, ensure_ascii=False)
