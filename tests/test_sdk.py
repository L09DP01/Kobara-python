import hashlib
import hmac
import json
import time
import unittest
from unittest.mock import Mock

from kobara import Kobara, KobaraAPIError, KobaraSignatureVerificationError, __version__


class KobaraSdkV2Tests(unittest.TestCase):
    def setUp(self):
        self.client = Kobara("kbr_sk_live_example")
        self.client.session.request = Mock()
        self.client.session.request.return_value.status_code = 200
        self.client.session.request.return_value.json.return_value = {
            "status": "success",
            "data": {"id": "example"},
        }

    def test_version_and_default_base_url(self):
        self.assertEqual(__version__, "2.0.0")
        self.assertEqual(self.client.base_url, "https://api.kobara.app/v1")

    def test_payment_uses_v1_route_and_idempotency(self):
        self.client.payments.create({"amount": 2500, "provider": "kobara"})
        _, url = self.client.session.request.call_args.args
        kwargs = self.client.session.request.call_args.kwargs
        self.assertEqual(url, "https://api.kobara.app/v1/payments")
        self.assertIn("Idempotency-Key", kwargs["headers"])
        self.assertEqual(kwargs["timeout"], 30)

    def test_withdrawal_uses_v1_route(self):
        self.client.withdrawals.create({
            "amount": 1000,
            "method": "moncash",
            "account_currency": "HTG",
            "wallet": "50934567890",
        })
        _, url = self.client.session.request.call_args.args
        self.assertEqual(url, "https://api.kobara.app/v1/withdrawals")

    def test_public_payment_paths_and_errors(self):
        for provider in ("moncash", "natcash", "paypal", "card", "kobara"):
            self.client.payments.create({"amount": 1300, "provider": provider}, idempotency_key="fixture-" + provider)
            call = self.client.session.request.call_args
            self.assertEqual(call.kwargs["json"]["provider"], provider)
            self.assertEqual(call.kwargs["headers"]["Idempotency-Key"], "fixture-" + provider)
        self.client.payments.get("fixture/id")
        self.assertEqual(self.client.session.request.call_args.args, ("GET", "https://api.kobara.app/v1/payments/fixture%2Fid"))
        self.client.payments.create_session({"payment_id": "fixture", "origin": "https://merchant.example", "order_reference": "ORDER-1", "payment_methods": ["card"]})
        self.assertEqual(self.client.session.request.call_args.args, ("POST", "https://api.kobara.app/v1/checkout/sessions"))
        self.client.session.request.return_value.status_code = 503
        self.client.session.request.return_value.json.return_value = {"error": "paypal_unavailable", "code": "PAYPAL_UNAVAILABLE", "data": {"id": "fixture"}}
        with self.assertRaises(KobaraAPIError) as ctx:
            self.client.payments.create({"amount": 1300, "provider": "paypal"})
        self.assertEqual((ctx.exception.status_code, ctx.exception.code, ctx.exception.payment_id), (503, "PAYPAL_UNAVAILABLE", "fixture"))

    def test_timestamped_webhook_signature(self):
        payload = json.dumps({"event_type": "payment.succeeded", "data": {"id": "pay_1"}})
        secret = "whsec_example"
        timestamp = int(time.time())
        digest = hmac.new(
            secret.encode("utf-8"),
            f"{timestamp}.{payload}".encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()

        event = self.client.webhooks.construct_event(
            payload,
            f"t={timestamp},v1={digest}",
            secret,
        )
        self.assertEqual(event["event_type"], "payment.succeeded")

        with self.assertRaises(KobaraSignatureVerificationError):
            self.client.webhooks.construct_event(payload, f"t={timestamp},v1={'0' * 64}", secret)


if __name__ == "__main__":
    unittest.main()
