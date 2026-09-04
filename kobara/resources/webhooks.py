import hmac
import hashlib
import json
import re
import time
from kobara.errors import KobaraSignatureVerificationError

class WebhooksResource:
    @staticmethod
    def construct_event(payload: str, signature: str, secret: str, tolerance_seconds: int = 300) -> dict:
        """
        Securely verify webhook payload signature locally using HMAC SHA-256
        """
        if not payload:
            raise KobaraSignatureVerificationError("Payload cannot be empty")
        if not signature:
            raise KobaraSignatureVerificationError("Kobara-Signature header is missing")
        if not secret:
            raise KobaraSignatureVerificationError("Webhook secret is missing")

        parts = dict(part.strip().split("=", 1) for part in signature.split(",") if "=" in part)
        try:
            timestamp = int(parts["t"])
            target_signature = parts["v1"]
        except (KeyError, ValueError):
            raise KobaraSignatureVerificationError("Invalid Kobara-Signature format")
        if not re.fullmatch(r"[a-fA-F0-9]{64}", target_signature):
            raise KobaraSignatureVerificationError("Invalid Kobara-Signature format")
        if abs(int(time.time()) - timestamp) > tolerance_seconds:
            raise KobaraSignatureVerificationError("Webhook timestamp is outside the tolerance window")

        # Compute signature
        computed = hmac.new(
            secret.encode("utf-8"),
            f"{timestamp}.{payload}".encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

        # Timing safe comparison
        if not hmac.compare_digest(computed.lower(), target_signature.lower()):
            raise KobaraSignatureVerificationError("Invalid signature. HMAC verification failed.")

        try:
            return json.loads(payload)
        except Exception as e:
            raise KobaraSignatureVerificationError(f"Failed to parse raw body payload as JSON: {str(e)}")
