from django.core.management.base import BaseCommand
from products.models import Product


class Command(BaseCommand):
    help = 'Fix product image paths to include products/ subdirectory'

    def handle(self, *args, **options):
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

        count = 0
        for product_id, image_path in updates.items():
            try:
                product = Product.objects.get(product_id=product_id)
                product.product_image = image_path
                product.save(update_fields=['product_image'])
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Updated {product_id}: {image_path}')
                )
                count += 1
            except Product.DoesNotExist:
                self.stdout.write(
                    self.style.WARNING(f'✗ Product {product_id} not found')
                )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'✗ Error updating {product_id}: {e}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'\nSuccessfully updated {count} products!')
        )
