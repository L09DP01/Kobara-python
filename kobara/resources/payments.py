from typing import Dict, Any, Optional
from uuid import uuid4
from urllib.parse import quote

class PaymentsResource:
    def __init__(self, client):
        self.client = client

    def create(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """
        Create a payment using the unified checkout or a supported provider.
        """
        headers = {}
        headers["Idempotency-Key"] = idempotency_key or str(uuid4())

        return self.client.request("POST", "/payments", json=payload, headers=headers)

    def get(self, payment_id: str) -> Dict[str, Any]:
        return self.client.request("GET", "/payments/" + quote(payment_id, safe=""))

    def create_session(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return self.client.request("POST", "/checkout/sessions", json=payload)
