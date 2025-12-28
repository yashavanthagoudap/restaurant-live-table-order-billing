# Restaurant Live Table Order & Billing System

## Overview
A Django-based restaurant management system that provides real-time visibility into
table occupancy, menu orders, and billing workflows with role-based access for staff.

The project is designed with a focus on clean architecture, data integrity, and
production-safe backend practices rather than UI complexity.


## Features
- Live table management with status tracking (Available, Occupied, Bill Requested, Closed)
- Menu and order management with support for multiple items and quantities
- Automatic table occupancy handling when an order is placed
- Billing with item-level calculation, tax, and payment handling
- Automatic table status reset after successful payment
- Role-based access control (Waiter, Cashier, Manager)
- Background task for monitoring pending bills (Celery)


## Tech Stack
- **Backend**: Django 4.2
- **Database**: SQLite (default)
- **Background Tasks**: Celery
- **UI**: Django Admin


## Project Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yashavanthagoudap/restaurant-live-table-order-billing.git
cd restaurant-live-table-order-billing
````

### 2. Create and Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # Linux / Mac
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Access the application at:

```
http://127.0.0.1:8000/admin
```

## Demo Credentials

| Role    | Username | Password   |
| ------- | -------- | ---------- |
| Waiter  | waiter   | waiter123  |
| Cashier | cashier  | cashier123 |
| Manager | manager  | manager123 |

---

## How to Use the System

### Manager

* Create and manage tables
* Create and manage menu items
* View orders and billing information

### Waiter

* Create orders for tables
* Add multiple menu items with quantities
* Update order status (Placed → In Kitchen → Served)

### Cashier

* Generate bills for tables
* Calculate totals and tax
* Mark bills as paid

---

## Billing Details

Billing is generated at the table level.
When a bill is created, the system dynamically derives bill items from all
`OrderItem` records associated with the table.

Each bill includes:

* Menu items
* Quantities per item
* Subtotal
* Flat tax (5%)
* Final total amount

Bill items and quantities are fetched from the related `OrderItem` records at billing
time, ensuring consistency between orders and billing data.


## Table Status Update After Payment

When a bill is marked as **PAID**, the system automatically resets the corresponding
table status back to **AVAILABLE**.

This operation is handled using an **atomic database transaction** to ensure that:

* The bill status update
* The table status reset

both succeed together, preventing inconsistent states.


## Background Task / Notifications

A background task is implemented using **Celery** to periodically check for bills
that remain in a **PENDING** state.

This task demonstrates background processing capability by logging pending bill alerts.
In a production setup, this can be extended to trigger email or in-app notifications
for staff or managers.


## Architecture & Design Decisions

* **Modular Django Apps**
  The project is structured into `tables`, `menu`, `orders`, and `billing` apps to
  separate concerns and improve maintainability.

* **Service Layer Pattern**
  Business logic such as billing calculation and payment handling is implemented in
  service modules instead of models to keep models lightweight and testable.

* **Enums with TextChoices**
  Django `TextChoices` are used for table and order statuses to avoid magic strings
  and ensure safer state transitions.

* **Database-Level Integrity**
  Database constraints (`CheckConstraint`, `UniqueConstraint`) and indexes are used
  to enforce data correctness and improve query performance.

* **Atomic Transactions**
  Billing payment and table reset operations are wrapped in database transactions
  to guarantee consistency during failures.

* **Role-Based Access Control (RBAC)**
  Implemented using Django Groups and permissions for Waiter, Cashier, and Manager roles.

* **Monetary Precision**
  All financial calculations use Python `Decimal` to avoid floating-point precision issues.



## Workflow Overview

1. Manager configures tables and menu items.
2. Waiter places an order for a table (table automatically moves to **OCCUPIED**).
3. Orders progress through **PLACED → IN_KITCHEN → SERVED**.
4. Cashier generates a bill and calculates total including tax.
5. Payment is marked as **PAID** using an atomic transaction.
6. Table status resets to **AVAILABLE** automatically.


## Alignment With Assignment Requirements

* **Table Management**: Implemented with live status tracking and automatic transitions
* **Menu & Orders**: Orders support multiple items and quantities
* **Billing**: Item-based billing with tax calculation and payment handling
* **Role-Based Access**: Waiter, Cashier, and Manager via Django RBAC
* **Background Processing**: Implemented using Celery


## Future Improvements

* REST APIs using Django REST Framework
* Real-time table dashboard using Django Channels
* PDF bill export
* Dockerized deployment
