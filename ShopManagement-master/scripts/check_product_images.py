import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop.settings')
django.setup()
from products.models import Product
print('count', Product.objects.count())
for p in Product.objects.all():
    print(p.product_id, repr(p.product_image.name), p.product_image.url if p.product_image else None)
