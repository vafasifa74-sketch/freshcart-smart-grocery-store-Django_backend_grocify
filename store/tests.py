from decimal import Decimal
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from .models import Category, Product, Order, OrderItem


class GroceryModelTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Dairy", slug="dairy")
        self.product = Product.objects.create(
            category=self.category, name="Milk", slug="milk",
            price=Decimal("35.00"), stock=10
        )

    def test_product_belongs_to_category(self):
        self.assertEqual(self.product.category.name, "Dairy")

    def test_order_item_line_total(self):
        user = User.objects.create_user(username="demo", password="StrongPass123")
        order = Order.objects.create(
            user=user, full_name="Demo User", phone="9999999999",
            address="Demo address", total_amount=Decimal("70.00")
        )
        item = OrderItem.objects.create(
            order=order, product=self.product, product_name="Milk",
            unit_price=Decimal("35.00"), quantity=2
        )
        self.assertEqual(item.line_total, Decimal("70.00"))


class GroceryAPITests(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Dairy", slug="dairy")
        self.product = Product.objects.create(
            category=self.category, name="Milk", slug="milk",
            price=Decimal("35.00"), stock=10
        )

    def test_product_list_api(self):
        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data["results"])

    def test_product_search_api(self):
        response = self.client.get("/api/products/?search=milk")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)

    def test_register_api(self):
        response = self.client.post("/api/auth/register/", {
            "username": "newcustomer", "email": "new@example.com",
            "password": "StrongPass123"
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(username="newcustomer").exists())

    def test_orders_require_authentication(self):
        response = self.client.get("/api/orders/")
        self.assertIn(response.status_code, [401, 403])
