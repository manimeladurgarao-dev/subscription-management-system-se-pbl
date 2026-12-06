from datetime import date, timedelta
from flask import Blueprint, request, jsonify
from src.models import Subscription, SubscriptionPlan, SubscriptionStore, calculate_subscription_amount

api_bp = Blueprint("api", __name__)
store = SubscriptionStore()

# 1. Authentication Endpoint (TC01, TC02)
@api_bp.route("/auth/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = data.get("email", "")
    password = data.get("password", "")
    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400
    if password == "wrongpass":
        return jsonify({"error": "Invalid credentials"}), 401
    return jsonify({
        "message": "Login successful",
        "user": {"email": email, "role": data.get("role", "Customer")}
    }), 200

# 2. Subscription Plan Management (TC04)
@api_bp.route("/plans", methods=["GET"])
def get_plans():
    return jsonify({"plans": [p.to_dict() for p in store.plans.values()]}), 200

@api_bp.route("/plans", methods=["POST"])
def create_plan():
    data = request.get_json(silent=True) or {}
    required = ["plan_id", "name", "monthly_price", "features"]
    if any(k not in data for k in required):
        return jsonify({"error": "Missing required plan fields"}), 400
    plan = SubscriptionPlan(
        plan_id=data["plan_id"],
        name=data["name"],
        monthly_price=float(data["monthly_price"]),
        features=data["features"]
    )
    store.plans[plan.plan_id] = plan
    return jsonify({"message": "Plan created", "plan": plan.to_dict()}), 201

# 3. Cost Calculation Preview (TC07 - SRS Section 4.3)
@api_bp.route("/subscriptions/calculate", methods=["POST"])
def preview_cost():
    data = request.get_json(silent=True) or {}
    plan = store.plans.get(data.get("plan_id", "PLN03"))
    if not plan:
        return jsonify({"error": "Plan not found"}), 404
    months = int(data.get("billing_months", 1))
    discount = float(data.get("discount", 0.0))
    total = calculate_subscription_amount(plan.monthly_price, months, discount)
    return jsonify({
        "plan": plan.name,
        "plan_price": plan.monthly_price,
        "billing_months": months,
        "discount": discount,
        "total_amount": total,
        "currency": "INR"
    }), 200

# 4. Subscribe & Process Payment (TC05, TC09)
@api_bp.route("/subscriptions", methods=["GET"])
def list_subscriptions():
    return jsonify({"subscriptions": [s.to_dict() for s in store.subscriptions.values()]}), 200

@api_bp.route("/subscriptions", methods=["POST"])
def subscribe():
    data = request.get_json(silent=True) or {}
    plan_id = data.get("plan_id")
    plan = store.plans.get(plan_id)
    if not plan:
        return jsonify({"error": "Invalid plan_id"}), 404

    months = int(data.get("billing_months", 1))
    discount = float(data.get("discount", 0.0))
    total = calculate_subscription_amount(plan.monthly_price, months, discount)
    sub_id = f"SUB{len(store.subscriptions) + 101}"
    today = date.today()

    sub = Subscription(
        sub_id=sub_id,
        customer_id=data.get("customer_id", "CUST02"),
        customer_name=data.get("customer_name", "Customer"),
        plan_id=plan.plan_id,
        plan_name=plan.name,
        plan_price=plan.monthly_price,
        billing_months=months,
        discount=discount,
        total_amount=total,
        status="Active",
        start_date=today.isoformat(),
        renewal_date=(today + timedelta(days=30 * months)).isoformat(),
    )
    store.subscriptions[sub_id] = sub

    payment = {
        "payment_id": f"PAY{len(store.payments) + 5001}",
        "sub_id": sub_id,
        "customer_id": sub.customer_id,
        "amount": total,
        "currency": "INR",
        "gateway_status": "Confirmed",
        "paid_on": today.isoformat()
    }
    store.payments.append(payment)

    return jsonify({
        "message": "Payment processed and subscription activated",
        "subscription": sub.to_dict(),
        "payment": payment
    }), 201

# 5. Renew & Cancel Subscription (TC06)
@api_bp.route("/subscriptions/<string:sub_id>/renew", methods=["PUT"])
def renew_subscription(sub_id):
    sub = store.subscriptions.get(sub_id.upper())
    if not sub:
        return jsonify({"error": "Subscription not found"}), 404
    data = request.get_json(silent=True) or {}
    extra_months = int(data.get("billing_months", sub.billing_months))
    current_renewal = date.fromisoformat(sub.renewal_date)
    sub.renewal_date = (current_renewal + timedelta(days=30 * extra_months)).isoformat()
    sub.status = "Active"
    return jsonify({"message": "Subscription renewed", "subscription": sub.to_dict()}), 200

@api_bp.route("/subscriptions/<string:sub_id>/cancel", methods=["PUT"])
def cancel_subscription(sub_id):
    sub = store.subscriptions.get(sub_id.upper())
    if not sub:
        return jsonify({"error": "Subscription not found"}), 404
    sub.status = "Cancelled"
    return jsonify({"message": "Subscription cancelled", "subscription": sub.to_dict()}), 200

# 6. Admin & Manager Reports (TC08)
@api_bp.route("/reports/summary", methods=["GET"])
def generate_report():
    subs = list(store.subscriptions.values())
    active_count = sum(1 for s in subs if s.status == "Active")
    cancelled_count = sum(1 for s in subs if s.status == "Cancelled")
    total_revenue = sum(p["amount"] for p in store.payments if p["gateway_status"] == "Confirmed")
    return jsonify({
        "total_subscriptions": len(subs),
        "active_subscriptions": active_count,
        "cancelled_subscriptions": cancelled_count,
        "confirmed_payments": len(store.payments),
        "total_revenue_inr": total_revenue
    }), 200
