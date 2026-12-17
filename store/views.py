from decimal import Decimal
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .models import Category, Product, Order, OrderItem
from .forms import RegisterForm, CheckoutForm

def home(request):
    products = Product.objects.filter(is_available=True, stock__gt=0).select_related("category")
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    if q: products = products.filter(Q(name__icontains=q) | Q(description__icontains=q))
    if category: products = products.filter(category__slug=category)
    return render(request, "store/home.html", {
        "products": products, "categories": Category.objects.all(), "search_query": q,
        "selected_category": category
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    return render(request, "store/product_detail.html", {"product": product})

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("home")
    else: form = RegisterForm()
    return render(request, "store/register.html", {"form": form})

def _cart_items(request):
    cart_data = request.session.get("cart", {})
    products = Product.objects.filter(id__in=cart_data.keys())
    rows, total = [], Decimal("0.00")
    for product in products:
        quantity = int(cart_data.get(str(product.id), 0))
        if quantity > 0:
            line_total = product.price * quantity
            rows.append({"product": product, "quantity": quantity, "line_total": line_total})
            total += line_total
    return rows, total

def cart(request):
    rows, total = _cart_items(request)
    return render(request, "store/cart.html", {"rows": rows, "total": total})

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id, is_available=True)
    cart_data = request.session.get("cart", {})
    current = int(cart_data.get(str(product_id), 0))
    if current >= product.stock:
        messages.warning(request, "There is not enough stock available.")
    else:
        cart_data[str(product_id)] = current + 1
        request.session["cart"] = cart_data
        messages.success(request, f"{product.name} added to your cart.")
    return redirect(request.META.get("HTTP_REFERER", "home"))

def update_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    if request.method == "POST":
        try: quantity = int(request.POST.get("quantity", "1"))
        except ValueError: quantity = 1
        cart_data = request.session.get("cart", {})
        if quantity <= 0: cart_data.pop(str(product_id), None)
        elif quantity <= product.stock: cart_data[str(product_id)] = quantity
        else: messages.warning(request, f"Only {product.stock} units are available.")
        request.session["cart"] = cart_data
    return redirect("cart")

def remove_from_cart(request, product_id):
    cart_data = request.session.get("cart", {})
    cart_data.pop(str(product_id), None)
    request.session["cart"] = cart_data
    return redirect("cart")

@login_required
def checkout(request):
    rows, total = _cart_items(request)
    if not rows:
        messages.info(request, "Your cart is empty.")
        return redirect("home")
    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                # Lock product rows and validate stock before creating order.
                order = Order.objects.create(user=request.user, full_name=form.cleaned_data["full_name"],
                    phone=form.cleaned_data["phone"], address=form.cleaned_data["address"],
                    total_amount=total)
                for row in rows:
                    product = Product.objects.select_for_update().get(pk=row["product"].pk)
                    if product.stock < row["quantity"]:
                        messages.error(request, f"Insufficient stock for {product.name}. Please update your cart.")
                        order.delete()
                        return redirect("cart")
                    OrderItem.objects.create(order=order, product=product, product_name=product.name,
                        unit_price=product.price, quantity=row["quantity"])
                    product.stock -= row["quantity"]
                    product.save(update_fields=["stock"])
            request.session["cart"] = {}
            messages.success(request, f"Order #{order.id} placed successfully. Demo checkout: no real payment was taken.")
            return redirect("order_history")
    else: form = CheckoutForm(initial={"full_name": request.user.get_full_name() or request.user.username,
                                       "phone": ""})
    return render(request, "store/checkout.html", {"form": form, "rows": rows, "total": total})

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).prefetch_related("items")
    return render(request, "store/orders.html", {"orders": orders})
