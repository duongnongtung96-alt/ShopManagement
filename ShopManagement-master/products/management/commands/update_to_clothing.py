from django.core.management.base import BaseCommand
from products.models import Product, Cart, Orders, OrderDetails

class Command(BaseCommand):
    help = 'Update database with clothing products'
    
    def handle(self, *args, **options):
        # Xóa dữ liệu cũ
        self.stdout.write("Deleting old data...")
        Product.objects.all().delete()
        Cart.objects.all().delete()
        Orders.objects.all().delete()
        OrderDetails.objects.all().delete()
        
        self.stdout.write(self.style.SUCCESS("✓ Đã xóa dữ liệu cũ!"))
        
        # Thêm dữ liệu quần áo
        clothing_data = [
            {
                'product_id': 'C001',
                'product_name': 'Váy Nữ Thanh Lịch',
                'product_image': 'products/OIP.jpg',
                'company': 'DVH Fashion',
                'product_description': 'Váy nữ dáng dài thanh lịch, phù hợp dự tiệc và sự kiện.',
                'quantity_in_stock': 30,
                'sell_price': 790000
            },
            {
                'product_id': 'C002',
                'product_name': 'Áo Sơ Mi Nam',
                'product_image': 'products/OIP (1).jpg',
                'company': 'DVH Fashion',
                'product_description': 'Áo sơ mi nam công sở, kiểu dáng trẻ trung và thoáng mát.',
                'quantity_in_stock': 25,
                'sell_price': 450000
            },
            {
                'product_id': 'C003',
                'product_name': 'Áo Khoác Da Nữ',
                'product_image': 'products/OIP (2).jpg',
                'company': 'DVH Fashion',
                'product_description': 'Áo khoác da cao cấp, phong cách thời trang hiện đại.',
                'quantity_in_stock': 20,
                'sell_price': 1190000
            },
            {
                'product_id': 'C004',
                'product_name': 'Quần Jeans Nam',
                'product_image': 'products/OIP (3).jpg',
                'company': 'DVH Fashion',
                'product_description': 'Quần jeans nam rách gối, phong cách cá tính và tiện dụng.',
                'quantity_in_stock': 22,
                'sell_price': 620000
            },
            {
                'product_id': 'C005',
                'product_name': 'Váy Dự Tiệc Nữ',
                'product_image': 'products/OIP (4).jpg',
                'company': 'DVH Fashion',
                'product_description': 'Váy dự tiệc sang trọng, đắm ôm tôn dáng.',
                'quantity_in_stock': 18,
                'sell_price': 920000
            },
            {
                'product_id': 'C006',
                'product_name': 'Áo Khoác Bomber Nam',
                'product_image': 'products/OIP (5).jpg',
                'company': 'DVH Fashion',
                'product_description': 'Áo khoác bomber cá tính, phù hợp phong cách đường phố.',
                'quantity_in_stock': 24,
                'sell_price': 780000
            },
            {
                'product_id': 'C007',
                'product_name': 'Áo Len Mùa Đông',
                'product_image': 'products/OIP (6).jpg',
                'company': 'DVH Fashion',
                'product_description': 'Áo len dày ấm áp, phong cách thời trang cho mùa lạnh.',
                'quantity_in_stock': 27,
                'sell_price': 550000
            },
            {
                'product_id': 'C008',
                'product_name': 'Áo Kiểu Nữ Sang Trọng',
                'product_image': 'products/OIP (7).jpg',
                'company': 'DVH Fashion',
                'product_description': 'Áo kiểu nữ nữ tính, phù hợp dùng đi chơi và gặp gỡ bạn bè.',
                'quantity_in_stock': 21,
                'sell_price': 680000
            },
        ]
        
        for data in clothing_data:
            Product.objects.create(**data)
            self.stdout.write(self.style.SUCCESS(f"✓ Đã thêm: {data['product_name']}"))
        
        self.stdout.write(self.style.SUCCESS("\n" + "="*60))
        self.stdout.write(self.style.SUCCESS("✓ SHOP QUẦN ÁO THỜI TRANG DVH ĐÃ ĐƯỢC CẬP NHẬT!"))
        self.stdout.write(self.style.SUCCESS("="*60))
        self.stdout.write(self.style.SUCCESS(f"\nTổng {len(clothing_data)} sản phẩm quần áo đã được thêm!"))
