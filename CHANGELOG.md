# Changelog

## 2.1.0

- Add payment status retrieval and checkout session creation.
- Expose public API error codes and the existing payment ID when available.
- Test all five payment integration paths.

## 2.0.0

- Use the canonical `https://api.kobara.app/v1` base URL.
- Support all Production payment provider selectors.
- Align MonCash and NatCash withdrawals with Production.
- Generate idempotency keys automatically.
- Verify timestamped webhook signatures with replay protection.
- Remove public v1 methods that did not exist and returned 404.
