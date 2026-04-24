#!/usr/bin/env python
import os
import sys
import django

# Setup Django
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop.settings')
django.setup()

from products.models import Product

# Update product image paths
updates = {
    'C001': 'products/OIP.jpg',
    'C002': 'products/OIP (1).jpg',
    'C003': 'products/OIP (2).jpg',
    'C004': 'products/OIP (3).jpg',
    'C005': 'products/OIP (4).jpg',
    'C006': 'products/OIP (5).jpg',
    'C007': 'products/OIP (6).jpg',
    'C008': 'products/OIP (7).jpg',
}

for product_id, image_path in updates.items():
    try:
        product = Product.objects.get(product_id=product_id)
        product.product_image = image_path
        product.save(update_fields=['product_image'])
        print(f"✓ Updated {product_id}: {image_path}")
    except Product.DoesNotExist:
        print(f"✗ Product {product_id} not found")
    except Exception as e:
        print(f"✗ Error updating {product_id}: {e}")

print("\nDone!")
