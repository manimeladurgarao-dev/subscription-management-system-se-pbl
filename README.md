# Subscription Management System — Software Engineering PBL

A web-based **Subscription Management System** built as part of the Software Engineering Project-Based Learning (PBL) curriculum. The platform automates customer registration, subscription plan selection, billing calculation (`Total = (Plan Price × Billing Period) − Discount`), payment processing, renewal/cancellation workflows, and administrative reporting.

## Team & Project Details
* **Team Leader:** Manimela Durgarao (2025DICBT10136)
* **Institution:** Vasireddy Venkatadri International Technological University (VVITU)
* **Tech Stack:** HTML, CSS, JavaScript, Bootstrap, Python (Flask), MySQL, Postman

## Repository Structure
```text
├── docs/                  # PBL Project Documentation (Subscription_Management_System_SRS.docx)
├── presentation/          # Project Presentation (Subscription_Management_System_PPT.pptx)
├── src/                   # Modular Source Code Snippets & MySQL Schema
│   ├── app.py             # Main Flask application entry point & billing logic
│   ├── models.py          # Data models for Customers, Plans, Subscriptions & Payments
│   ├── schema.sql         # MySQL relational database schema & seed data
│   └── .env.example       # Sample environment configuration
├── apis/                  # REST API Implementation & Specifications
│   ├── routes.py          # RESTful endpoints for Plans, Subscriptions, Payments & Reports
│   └── api_spec.md        # Endpoint documentation, JSON payloads, test cases & cURL commands
├── requirements.txt       # Python dependencies
├── .gitignore             # Ignored cache & environment files
└── README.md              # Project overview and setup guide
```

## Core Modules (From SRS)
1. **Login & Authentication:** Role-based access for Customers, Subscription Managers, and Administrators.
2. **Customer Management:** Customer registration, profile tracking, and status monitoring.
3. **Subscription Plan Management:** Create and manage plans (Basic, Standard, Premium) with flexible billing periods.
4. **Payment Management:** Automated cost calculation (`Plan Price × Billing Period − Discount`) and payment confirmation.
5. **Subscription Activation & Tracking:** Real-time active/expired status and renewal date tracking.
6. **Renewal & Cancellation Management:** Seamless plan renewal and cancellation workflows.
7. **Report Generation:** Administrative summary reports on active subscriptions and revenue.

## Quick Setup & Run
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure environment variables:
   ```bash
   cp src/.env.example .env
   ```
4. Start the Flask server:
   ```bash
   python src/app.py
   ```

## AI-Assisted Development Notes
AI tools were used during the Construction and Testing phases to:
* Scaffold modular REST API endpoints for plan selection, billing calculation, payment confirmation, and renewals.
* Design normalized MySQL tables (`customers`, `plans`, `subscriptions`, `payments`) with foreign key constraints.
* Structure API documentation, Postman/cURL test cases (`TC01`–`TC10`), and presentation slides aligned with the SRS.
