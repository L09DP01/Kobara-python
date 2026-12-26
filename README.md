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
## Vérification et session carte

Avec les méthodes de la branche source actuelle :

```python
result = client.payments.get(payment["data"]["id"])
# Vérifiez le montant, la devise, l'environnement et le statut côté serveur.
```

Pour une commande créée avec provider card :

```python
session = client.payments.create_session({
    "payment_id": payment["data"]["id"],
    "origin": "https://shop.example",
    "order_reference": "ORDER-1001",
    "payment_methods": ["card"],
})
```

Utilisez [le SDK navigateur](https://docs.kobara.app/docs/payment-sdk) avec la session. Pour les parcours de redirection, suivez checkout_url retournée. KobaraAPIError expose status_code, code et payment_id lorsqu'ils sont disponibles. Vérifiez toute tentative incertaine avant de réessayer.

Tests : `python -m unittest discover -s tests`. Les nouvelles méthodes nécessitent une version du package qui les contient.
