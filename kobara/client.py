import requests
from typing import Optional, Dict, Any
from kobara.errors import KobaraAPIError
from kobara.resources.payments import PaymentsResource
from kobara.resources.withdrawals import WithdrawalsResource
from kobara.resources.webhooks import WebhooksResource

class KobaraClient:
    def __init__(self, api_key: str, base_url: Optional[str] = None):
        if not api_key:
            raise ValueError("API Key (api_key) is required to initialize KobaraClient")

        self.api_key = api_key
        self.base_url = (base_url or "https://api.kobara.app/v1").rstrip("/")

        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "Kobara-Python/2.0.0",
        })

        # Register Resources
        self.payments = PaymentsResource(self)
        self.withdrawals = WithdrawalsResource(self)
        self.webhooks = WebhooksResource()

    def request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """
        Internal request dispatcher with error formatting and exception raised.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        kwargs.setdefault("timeout", 30)

        try:
            response = self.session.request(method, url, **kwargs)
        except requests.RequestException as e:
            raise RuntimeError(f"Failed to connect to Kobara API: {str(e)}")

        try:
            data = response.json()
        except ValueError:
            data = {}
        if not isinstance(data, dict):
            data = {}

        if not (200 <= response.status_code < 300):
            message = data.get("message") or data.get("error") or response.reason or "Unknown API Error"
            if not isinstance(message, str):
                message = str(message)
            error_type = data.get("type", "api_error")
            code = data.get("code") or data.get("error")
            payment = data.get("data")
            raise KobaraAPIError(message, status_code=response.status_code, error_type=error_type,
                                 code=code if isinstance(code, str) else None,
                                 payment_id=payment.get("id") if isinstance(payment, dict) else None)

        return data

# Export alias to match traditional class names
Kobara = KobaraClient
