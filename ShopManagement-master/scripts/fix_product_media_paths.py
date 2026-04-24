import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop.settings')
django.setup()
from products.models import Product

updated = 0
for p in Product.objects.all():
    if p.product_image and not p.product_image.name.startswith('products/'):
        new_name = 'products/' + p.product_image.name
        print(f"Fixing {p.product_id}: {p.product_image.name} -> {new_name}")
        p.product_image.name = new_name
        p.save(update_fields=['product_image'])
        updated += 1

print(f"Updated {updated} product image paths.")
