from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product

class Command(BaseCommand):
    help = "Load sample grocery categories and products"
    def handle(self, *args, **options):
        data = {
            "Fruits": [("Apple", 180, 40), ("Banana", 60, 80), ("Orange", 90, 50)],
            "Vegetables": [("Tomato", 35, 100), ("Potato", 40, 100), ("Carrot", 55, 60)],
            "Dairy": [("Milk 1L", 62, 50), ("Curd 500g", 38, 40), ("Butter 100g", 58, 30)],
            "Pantry": [("Rice 1kg", 75, 100), ("Wheat Flour 1kg", 52, 80), ("Sugar 1kg", 48, 80)],
        }
        for category_name, products in data.items():
            category, _ = Category.objects.get_or_create(
                slug=slugify(category_name), defaults={"name": category_name})
            for name, price, stock in products:
                Product.objects.get_or_create(
                    slug=slugify(name),
                    defaults={"category": category, "name": name, "price": price,
                              "stock": stock, "description": f"Fresh quality {name.lower()}."})
        self.stdout.write(self.style.SUCCESS("Sample grocery data loaded."))
