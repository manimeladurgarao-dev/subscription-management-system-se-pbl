from dataclasses import dataclass, asdict
from datetime import date, timedelta
from typing import Dict, List, Optional

@dataclass
class SubscriptionPlan:
    plan_id: str
    name: str
    monthly_price: float
    features: str
    is_active: bool = True

    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class Subscription:
    sub_id: str
    customer_id: str
    customer_name: str
    plan_id: str
    plan_name: str
    plan_price: float
    billing_months: int
    discount: float
    total_amount: float
    status: str
    start_date: str
    renewal_date: str

    def to_dict(self) -> Dict:
        return asdict(self)


def calculate_subscription_amount(plan_price: float, billing_months: int, discount: float = 0.0) -> float:
    """SRS Section 4.3: Total Subscription Amount = (Plan Price * Billing Period) - Discount"""
    gross = plan_price * billing_months
    return round(max(gross - discount, 0.0), 2)


class SubscriptionStore:
    """In-memory data repository reflecting the MySQL schema for modular testing."""

    def __init__(self):
        self.plans: Dict[str, SubscriptionPlan] = {
            "PLN01": SubscriptionPlan("PLN01", "Basic", 199.0, "1 User, Standard Support, Monthly Reports"),
            "PLN02": SubscriptionPlan("PLN02", "Standard", 349.0, "5 Users, Priority Support, Auto-Renewal Alerts"),
            "PLN03": SubscriptionPlan("PLN03", "Premium", 500.0, "Unlimited Users, 24/7 Support, Full Analytics"),
        }

        today = date.today()
        self.subscriptions: Dict[str, Subscription] = {
            "SUB101": Subscription(
                sub_id="SUB101",
                customer_id="CUST01",
                customer_name="ABC",
                plan_id="PLN03",
                plan_name="Premium",
                plan_price=500.0,
                billing_months=3,
                discount=50.0,
                total_amount=1450.0,
                status="Active",
                start_date=today.isoformat(),
                renewal_date=(today + timedelta(days=90)).isoformat(),
            )
        }
        self.payments: List[Dict] = [
            {
                "payment_id": "PAY5001",
                "sub_id": "SUB101",
                "customer_id": "CUST01",
                "amount": 1450.0,
                "currency": "INR",
                "gateway_status": "Confirmed",
                "paid_on": today.isoformat(),
            }
        ]
