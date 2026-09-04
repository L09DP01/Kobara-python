# Kobara Python SDK

SDK serveur officiel pour les paiements Kobara, les retraits MonCash/NatCash et la vérification des webhooks.

```bash
pip install kobara
```

```python
from kobara import Kobara

client = Kobara(api_key="kbr_sk_live_...")
payment = client.payments.create({
    "amount": 2500,
    "currency": "HTG",
    "provider": "kobara",
    "success_url": "https://shop.example/success",
    "cancel_url": "https://shop.example/cancel",
}, idempotency_key="payment-1001")

print(payment["data"]["checkout_url"])
```

Les fournisseurs acceptés sont `kobara`, MonCash, NatCash, carte, PayPal, Apple Pay et Google Pay, avec leurs identifiants détaillés dans la documentation. Leur disponibilité dépend des activations du marchand et du système.

```python
withdrawal = client.withdrawals.create({
    "amount": 1000,
    "method": "natcash",
    "account_currency": "HTG",
    "wallet": "50941234567",
}, idempotency_key="withdrawal-1001")
```

Les retraits API acceptent uniquement `moncash` et `natcash`. L'URL par défaut est `https://api.kobara.app/v1`; une UUID d'idempotence est générée si elle est omise.

Documentation: https://docs.kobara.app/docs/python-sdk
