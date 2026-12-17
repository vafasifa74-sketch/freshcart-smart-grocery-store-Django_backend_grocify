# FreshCart – 5 to 7 minute project demo

## Before the demo
1. Start MySQL and ensure the `smart_grocery` database exists.
2. Activate the virtual environment.
3. Run `python manage.py migrate`.
4. Run `python manage.py seed_products`.
5. Create an admin using `python manage.py createsuperuser` if one does not exist.
6. Start the server using `python manage.py runserver`.

## Demo flow
1. Open `http://127.0.0.1:8000/` and explain the grocery product listing.
2. Search for a product such as "milk"; show category filtering.
3. Register a customer account and log in.
4. Open a product, add it to the cart, and update the quantity.
5. Proceed to checkout, enter delivery details and place a demo order.
6. Open My Orders and show the saved order and its status.
7. Open `/admin/` as a staff administrator; add a category/product, adjust stock and update an order status.
8. Show `/api/products/` and `/api/products/?search=milk` to demonstrate the REST API.
9. Explain the database relationships: Category → Product; User → Order → OrderItem.

## Be transparent
Checkout creates a demo order and updates stock; it does not charge a card or UPI account. Do not describe this as a live payment gateway.
