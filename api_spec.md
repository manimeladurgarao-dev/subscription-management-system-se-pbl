# REST API Specification — Subscription Management System

Base URL: `http://localhost:5000/api/v1`

## API Endpoints Overview (Mapped to SRS Modules & Test Cases)

| Method | Endpoint | Module | Test Case | Description |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/auth/login` | Authentication | `TC01`, `TC02` | Validate customer/manager/admin login |
| `GET` | `/plans` | Plan Management | `TC04` | View all available subscription plans |
| `POST` | `/plans` | Plan Management | `TC04` | Add a new subscription plan (Manager/Admin) |
| `POST` | `/subscriptions/calculate` | Billing Engine | `TC07` | Calculate `Total = (Price × Months) − Discount` |
| `GET` | `/subscriptions` | Tracking | `TC09` | List all subscriptions and renewal dates |
| `POST` | `/subscriptions` | Activation & Payment | `TC05` | Process payment & activate subscription |
| `PUT` | `/subscriptions/{sub_id}/renew` | Renewal | `TC06` | Extend renewal date and keep status Active |
| `PUT` | `/subscriptions/{sub_id}/cancel` | Cancellation | — | Cancel an active subscription |
| `GET` | `/reports/summary` | Reporting | `TC08` | Generate active/cancelled & revenue report |

---

## Sample Request & Response (SRS Section 4.3 Calculation)

### Calculate & Subscribe (`POST /api/v1/subscriptions`)
**Request Payload:**
```json
{
  "customer_id": "CUST01",
  "customer_name": "ABC",
  "plan_id": "PLN03",
  "billing_months": 3,
  "discount": 50
}
```

**Response (`201 Created`):**
```json
{
  "message": "Payment processed and subscription activated",
  "subscription": {
    "sub_id": "SUB101",
    "customer_id": "CUST01",
    "customer_name": "ABC",
    "plan_id": "PLN03",
    "plan_name": "Premium",
    "plan_price": 500.0,
    "billing_months": 3,
    "discount": 50.0,
    "total_amount": 1450.0,
    "status": "Active",
    "start_date": "2026-12-06",
    "renewal_date": "2027-03-06"
  },
  "payment": {
    "payment_id": "PAY5001",
    "sub_id": "SUB101",
    "customer_id": "CUST01",
    "amount": 1450.0,
    "currency": "INR",
    "gateway_status": "Confirmed",
    "paid_on": "2026-12-06"
  }
}
```

## Quick cURL Commands for Verification
```bash
# View all plans
curl -X GET http://localhost:5000/api/v1/plans

# Calculate subscription amount (Premium ₹500 x 3 months - ₹50 discount = ₹1450)
curl -X POST http://localhost:5000/api/v1/subscriptions/calculate \
  -H "Content-Type: application/json" \
  -d '{"plan_id": "PLN03", "billing_months": 3, "discount": 50}'

# Generate Admin Summary Report
curl -X GET http://localhost:5000/api/v1/reports/summary
```
