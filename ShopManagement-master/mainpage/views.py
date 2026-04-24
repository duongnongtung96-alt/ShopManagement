from django.shortcuts import render
from django.http import HttpResponse
from products.models import Product

# Create your views here.


def home(request):
    products = Product.objects.all()[:6]  # Hiển thị 6 sản phẩm đầu tiên
    return render(request, 'index.html', {'products': products})


def fix_product_images(request):
    """Fix product image paths to include products/ subdirectory"""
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

    results = []
    for product_id, image_path in updates.items():
        try:
            product = Product.objects.get(product_id=product_id)
            product.product_image = image_path
            product.save(update_fields=['product_image'])
            results.append(f"✓ Updated {product_id}: {image_path}")
        except Product.DoesNotExist:
            results.append(f"✗ Product {product_id} not found")
        except Exception as e:
            results.append(f"✗ Error updating {product_id}: {e}")

    success_count = len([r for r in results if "✓" in r])
    html = '<br>'.join(results) + f'<br><br>Updated {success_count} products!'
    return HttpResponse(html)
