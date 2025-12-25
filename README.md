# 🍽️ Restaurant Live Table Order & Billing System

A Django-based restaurant management system that provides real-time visibility into table occupancy, menu orders, and billing workflows with role-based access for staff.

The system is designed with clean architecture, data integrity, and production-safe patterns in mind.


## 🚀 Features
- **Live Table Management**: Real-time status tracking (**Available**, **Occupied**, **Bill Requested**, **Closed**).
- **Order Lifecycle**: Full tracking from **Placed** → **In Kitchen** → **Served**.
- **Automation**: Automatic table occupancy handling on order creation and automatic table reset after payment.
- **Billing Engine**: Integrated tax calculation and secure payment processing.
- **Role-Based Access (RBAC)**: Dedicated groups and permissions for **Waiters**, **Cashiers**, and **Managers**.
- **Background Tasks**: Celery-powered alerts for pending bills to maintain operational awareness.


## 💻 Tech Stack
| Component | Technology |
| **Backend** | Django 4.2 |
| **Database** | SQLite (Default) |
| **Background Tasks** | Celery |
| **UI** | Django Admin |


## ⚙️ Setup Instructions

Follow these steps to get the development environment running:

```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate # Linux/Mac

# 2. Install dependencies
pip install -r requirements.txt

# 3. Setup Database
python manage.py migrate
python manage.py createsuperuser

# 4. Start the server
python manage.py runserver

```

> **Access the application at:** [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)


## 🔑 Demo Credentials

| Role | Username | Password |
| **Waiter** | `waiter` | `waiter123` |
| **Cashier** | `cashier` | `cashier123` |
| **Manager** | `manager` | `manager123` |


## 🏛️ Architecture & Design Decisions

1. **Modular Django Apps**: Responsibilities are separated into `tables`, `menu`, `orders`, and `billing` apps to improve clarity and scalability.
2. **Service Layer Pattern**: Business logic (billing calculations, payment handling) is implemented in service modules rather than models to keep models lightweight and improve testability.
3. **Enums with TextChoices**: Django `TextChoices` are used for table and order statuses to avoid magic strings and ensure safe state transitions.
4. **Database-Level Integrity**: Enforced via `CheckConstraint`, `UniqueConstraint`, and indexes for correctness and performance.
5. **Atomic Transactions**: Billing payments and table state updates are wrapped in database transactions to guarantee consistency and prevent partial updates.
6. **Monetary Precision**: All financial calculations use Python `Decimal` to avoid floating-point precision issues.


## 🔄 Workflow Overview

1. **Configuration**: Manager configures tables and menu items in the admin panel.
2. **Order Entry**: Waiter places an order for a table; the table automatically moves to **OCCUPIED**.
3. **Kitchen Flow**: Orders progress through the lifecycle: **PLACED** → **IN_KITCHEN** → **SERVED**.
4. **Billing**: Cashier generates a bill which calculates the total including tax.
5. **Payment**: Payment is marked as **PAID** using an atomic transaction.
6. **Auto-Reset**: The table status resets to **AVAILABLE** automatically upon successful payment.


## 📈 Future Improvements

* **REST APIs**: Integration using Django REST Framework (DRF).
* **Real-time Dashboard**: Live table updates using Django Channels and WebSockets.
* **Invoicing**: PDF bill export functionality.
* **Containerization**: Full Dockerized deployment setup.

---

## ⚙️ Background Task

A Celery background task periodically checks for bills that remain in a pending state and logs alerts for operational awareness.
