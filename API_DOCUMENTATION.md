# FreshCart REST API

Base URL for local demo: `http://127.0.0.1:8000/api/`

## Public endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/register/` | Create a customer account |
| POST | `/auth/token/` | Get an API token |
| GET | `/categories/` | List categories |
| GET | `/products/` | List available products |
| GET | `/products/?search=milk` | Search products |
| GET | `/products/?category=dairy` | Filter by category |
| GET | `/products/<slug>/` | View one product |

## Authenticated endpoint

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/orders/` | View the signed-in customer's orders |

For `/orders/`, send this header:

`Authorization: Token YOUR_TOKEN_HERE`

## Example requests

Register:
```json
{
  "username": "demo_customer",
  "email": "demo@example.com",
  "password": "StrongPass123"
}
```

Get token:
```json
{
  "username": "demo_customer",
  "password": "StrongPass123"
}
```

Product search:
`GET /api/products/?search=milk`

The API uses Django REST Framework pagination. Product and category endpoints are public read endpoints; order history requires authentication.
