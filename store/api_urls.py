from django.urls import path
from . import api_views

urlpatterns = [
    path("auth/register/", api_views.RegisterAPIView.as_view(), name="api_register"),
    path("auth/token/", api_views.LoginTokenAPIView.as_view(), name="api_token"),
    path("categories/", api_views.CategoryListAPIView.as_view(), name="api_categories"),
    path("products/", api_views.ProductListAPIView.as_view(), name="api_products"),
    path("products/<slug:slug>/", api_views.ProductDetailAPIView.as_view(), name="api_product_detail"),
    path("orders/", api_views.MyOrdersAPIView.as_view(), name="api_my_orders"),
]
