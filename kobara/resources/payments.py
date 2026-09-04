from typing import Dict, Any, Optional
from uuid import uuid4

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
