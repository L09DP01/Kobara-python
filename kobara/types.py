from typing import TypedDict, Optional, Literal, Dict, Any

class CustomerDict(TypedDict, total=False):
    name: str
    email: str
    phone: str

class PaymentCreateRequired(TypedDict):
    amount: float

class PaymentCreatePayload(PaymentCreateRequired, total=False):
    currency: str
    provider: Literal["kobara", "moncash", "moncash_web", "moncash_ussd", "natcash", "natcash_web", "natcash_ussd", "card", "carte", "paypal", "apple_pay", "google_pay"]
    description: str
    customer: CustomerDict
    success_url: str
    cancel_url: str
    metadata: Dict[str, Any]

class PaymentData(TypedDict):
    id: str
    reference: str
    amount: float
    net_amount: float
    fee_amount: float
    status: Literal["pending", "succeeded", "failed", "expired", "refunded"]
    environment: Literal["test", "live"]
    paid_at: Optional[str]
    checkout_url: str
    url: str
    payment_url: str
    paymentUrl: str

class PaymentCreateResponse(TypedDict):
    status: Literal["success"]
    data: PaymentData

class WithdrawalCreateRequired(TypedDict):
    amount: float
    wallet: str

class WithdrawalCreatePayload(WithdrawalCreateRequired, total=False):
    method: Literal["moncash", "natcash"]
    account_currency: Literal["HTG", "USD"]
    description: str

class WithdrawalData(TypedDict):
    id: str
    reference: str
    status: Literal["pending", "pending_approval", "completed"]
    method: Literal["moncash", "natcash"]
    amount: float
    fees: float
    net_amount: float
    currency: Literal["HTG", "USD"]
    payout_amount: float
    payout_currency: Literal["HTG"]
    exchange_rate: float
    wallet: str
    description: Optional[str]
    created_at: str

class WithdrawalResponseRequired(TypedDict):
    status: Literal["success"]
    data: WithdrawalData

class WithdrawalResponse(WithdrawalResponseRequired, total=False):
    verification_pending: bool
