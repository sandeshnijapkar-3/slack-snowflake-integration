# Slack–Snowflake Integration for Secure User Management

## 📌 Problem Statement

Managing Snowflake users manually via the Snowflake UI is error-prone, slow, and often requires elevated privileges.  
The goal of this project is to **enable secure Snowflake user operations directly from Slack** using slash commands, while enforcing **strong security, least privilege, and auditability**.

---

## 🎯 What This Project Does

This project allows **authorized Slack users** to:

- Create (onboard) Snowflake users
- Assign roles to users
- Reset Snowflake user passwords

All actions are:
- Triggered from Slack
- Executed securely via a Django backend
- Performed using a restricted Snowflake service account
- Fully auditable in Snowflake

---

## 🚀 Supported Slack Commands

```text
/snowflake onboard_user <username> <role>
/snowflake reset_password <username>
Examples
/snowflake onboard_user john analyst
/snowflake reset_password john
🧠 High-Level Architecture
Slack User
   |
   | Slash Command (/snowflake ...)
   v
Slack Platform
   |
   | Signed HTTPS POST
   v
Django Backend (Security + Orchestration)
   |
   | Snowflake Python Connector
   v
Snowflake (User / Role Management)
Key Design Principles
Slack is only a UI trigger

Django is the security and control layer

Snowflake is the execution and system of record

No direct Slack → Snowflake access

No ACCOUNTADMIN credentials in application code

🛠️ Technology Stack
Backend: Django (Python)

Integration: Slack Slash Commands

Data Platform: Snowflake

Connector: snowflake-connector-python

Local Exposure: ngrok (development only)

📁 Project Structure
slack-snowflake-integration/
│
├── core/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── slackbot/
│   ├── views.py
│   ├── urls.py
│   ├── utils/
│   │   └── slack_verifier.py
│   └── services/
│       ├── auth_service.py
│       ├── command_parser.py
│       ├── password_service.py
│       └── snowflake_service.py
│
├── manage.py
├── requirements.txt
└── README.md
❄️ Snowflake Design (Important)
Roles
ANALYST

Business role assigned to users

SLACK_USER_ADMIN

Automation role used by backend

Inherits SECURITYADMIN

Allowed to grant ANALYST

Service Account
User: SLACK_SERVICE_USER

Default Role: SLACK_USER_ADMIN

Used only by Django backend

Warehouse
ADMIN_WH

Lightweight warehouse for admin operations

🔐 Security Model
Slack Security
Requests verified using Slack signing secret

Replay attacks prevented using timestamp validation

Only allowlisted Slack users can execute commands

Snowflake Security
No ACCOUNTADMIN usage in backend

Restricted service account

Role-based access control (RBAC)

All actions logged in Snowflake query history

Password Handling
Passwords generated server-side using cryptographically secure randomness

Passwords never stored or logged

Returned as ephemeral Slack messages only

⚙️ Configuration
requirements.txt
django
snowflake-connector-python
Django Settings (Sanitized Example)
SLACK_SIGNING_SECRET = "<SLACK_SIGNING_SECRET>"

AUTHORIZED_SLACK_USERS = [
    "UXXXXXXXXXX"
]

SNOWFLAKE_CONFIG = {
    "user": "<SNOWFLAKE_SERVICE_USER>",
    "password": "<SNOWFLAKE_PASSWORD>",
    "account": "<ORG-ACCOUNT>",   # e.g. ziswqth-vi89719
    "warehouse": "ADMIN_WH",
    "role": "SLACK_USER_ADMIN",
}
▶️ Local Setup
1. Create virtual environment
python -m venv venv
venv\Scripts\activate
2. Install dependencies
pip install -r requirements.txt
3. Run Django server
python manage.py runserver 5000
4. Expose using ngrok
ngrok http 5000
5. Configure Slack Slash Command
Set Request URL:

https://<ngrok-url>/slack/commands/
🔄 Execution Flow (How It Works)
Common Flow
User runs slash command in Slack

Slack sends signed HTTPS POST to Django

Django verifies signature and authorizes user

Command is parsed and routed

Django connects to Snowflake using service account

Snowflake executes SQL

Django returns ephemeral response to Slack

Onboard User Flow
/snowflake onboard_user john analyst
Snowflake executes:

CREATE USER "JOHN" PASSWORD = '<temp_password>' MUST_CHANGE_PASSWORD = TRUE;
GRANT ROLE ANALYST TO USER JOHN;
Reset Password Flow
/snowflake reset_password john
Snowflake executes:

ALTER USER "JOHN" SET PASSWORD = '<new_password>' MUST_CHANGE_PASSWORD = TRUE;
✅ Testing & Verification
Verify User Creation
SHOW USERS LIKE 'JOHN';
Verify Role Assignment
SHOW GRANTS TO USER JOHN;
Verify Audit Trail
SELECT query_text, user_name, role_name
FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
WHERE user_name = 'SLACK_SERVICE_USER'
ORDER BY start_time DESC;
🧪 Why Roles Don’t Appear in SHOW USERS
Snowflake follows strict RBAC:

Users are identities

Roles are permissions

Role assignments are separate metadata

To see roles:

SHOW GRANTS TO USER JOHN;
🧠 Interview One-Liner
This project implements a secure Slack-driven Snowflake user management system using Django, enforcing request authentication, role-based authorization, least-privilege access, and full auditability.

🧩 Possible Enhancements
Approval workflow using Slack buttons

Secrets manager integration

Command-level authorization

One-time password delivery links