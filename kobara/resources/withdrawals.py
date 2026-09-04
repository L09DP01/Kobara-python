from typing import Dict, Any, Optional
from uuid import uuid4

class WithdrawalsResource:
    def __init__(self, client):
        self.client = client

    def create(self, payload: Dict[str, Any], idempotency_key: Optional[str] = None) -> Dict[str, Any]:
        """
        Request a MonCash or NatCash withdrawal.
        """
        headers = {}
        headers["Idempotency-Key"] = idempotency_key or str(uuid4())

        return self.client.request("POST", "/withdrawals", json=payload, headers=headers)
