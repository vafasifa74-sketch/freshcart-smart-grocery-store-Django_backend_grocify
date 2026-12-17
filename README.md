# FreshCart – Smart Grocery Store

A portfolio-ready Django grocery shopping application with a server-rendered customer website, MySQL database, Django Admin and a REST API powered by Django REST Framework.

## Features

### Customer website
- Customer registration, login and logout
- Product listing, product details, search and category filtering
- Session-based shopping cart with add, update and remove actions
- Checkout form, stock validation and order history
- Order status visibility

### Admin
- Manage product categories and products
- Update product prices, availability and inventory
- View orders and update order status

### REST API
- Customer registration and token login
- List categories and available products
- Search products and filter by category
- Retrieve product details
- Authenticated customer order history
- Pagination through Django REST Framework

### Engineering
- Relational data models using Django ORM
- MySQL database
- Transactional checkout and stock updates
- Automated model and API tests
- Sample product seed command

## Technology
Python 3.10+, Django 5, Django REST Framework, MySQL 8, HTML, CSS.

## Windows setup

1. Extract this ZIP and open the `smart_grocery_store` folder in VS Code.
2. Open the VS Code terminal in that folder.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

   If `mysqlclient` cannot install on Windows, use a compatible wheel/build setup for your Python version or install the MySQL C connector and build tools.

5. Create a MySQL database:

   ```sql
   CREATE DATABASE smart_grocery CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

6. Set database environment variables in PowerShell (replace the password):

   ```powershell
   $env:DB_NAME="smart_grocery"
   $env:DB_USER="root"
   $env:DB_PASSWORD="your_mysql_password"
   $env:DB_HOST="127.0.0.1"
   $env:DB_PORT="3306"
   $env:SECRET_KEY="replace-with-a-long-random-secret"
   $env:DEBUG="True"
   ```

7. Apply migrations and create an admin:

   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```

8. Load sample products:

   ```powershell
   python manage.py seed_products
   ```

9. Start the development server:

   ```powershell
   python manage.py runserver
   ```

10. Open:
    - Website: http://127.0.0.1:8000/
    - Admin: http://127.0.0.1:8000/admin/
    - API products: http://127.0.0.1:8000/api/products/
    - API categories: http://127.0.0.1:8000/api/categories/

## API quick test

Register:
`POST /api/auth/register/`

```json
{"username":"demo_customer","email":"demo@example.com","password":"StrongPass123"}
```

Get a token:
`POST /api/auth/token/`

```json
{"username":"demo_customer","password":"StrongPass123"}
```

Search products:
`GET /api/products/?search=milk`

View own orders:
`GET /api/orders/`

Send `Authorization: Token YOUR_TOKEN_HERE` for the orders endpoint.

See [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for details.

## Run tests

```powershell
python manage.py test store
```

## Demo walkthrough

Follow [DEMO_SCRIPT.md](DEMO_SCRIPT.md). It covers the customer journey, admin panel and REST API.

## Project structure

```text
smart_grocery_store/
├── grocery_project/       # Django settings and root URLs
├── store/                 # Models, forms, views, admin and APIs
├── templates/             # Customer website templates
├── static/store/          # CSS
├── API_DOCUMENTATION.md
├── DEMO_SCRIPT.md
├── INTERVIEW_PREPARATION.md
├── RESUME_PROJECT_ENTRY.md
├── requirements.txt
└── manage.py
```

## Scope and limitations

- Checkout is a demo order flow. No real card, UPI, Razorpay or Stripe payment is processed.
- Cart contents are stored in the user's session, not a persistent cart table.
- The API supports product browsing and customer order history; checkout is performed through the website.
- This is a local portfolio/demo project, not production-hardened. Production deployment requires secure secret management, HTTPS, stricter host configuration, logging, rate limiting, payment-provider integration and deployment testing.
