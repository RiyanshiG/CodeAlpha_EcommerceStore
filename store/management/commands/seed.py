from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from store.models import Category, Product


SAMPLE_PRODUCTS = [
    { 'name': 'Wireless Headphones', 'description': 'Over-ear noise cancelling headphones with 30hr battery life and premium sound quality.', 'price': 2499, 'category': 'Electronics', 'stock': 25, 'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400' },
    { 'name': 'Running Shoes', 'description': 'Lightweight mesh running shoes with cushioned sole for everyday comfort.', 'price': 1799, 'category': 'Footwear', 'stock': 40, 'image_url': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400' },
    { 'name': 'Cotton T-Shirt', 'description': 'Premium 100% cotton unisex t-shirt. Soft, breathable, and durable.', 'price': 499, 'category': 'Clothing', 'stock': 100, 'image_url': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400' },
    { 'name': 'Leather Wallet', 'description': 'Slim genuine leather wallet with 6 card slots and a coin pocket.', 'price': 899, 'category': 'Accessories', 'stock': 60, 'image_url': 'https://images.unsplash.com/photo-1627123424574-724758594e93?w=400' },
    { 'name': 'Stainless Steel Bottle', 'description': 'Double-wall insulated 1L water bottle. Keeps drinks cold for 24 hours.', 'price': 699, 'category': 'Kitchen', 'stock': 80, 'image_url': 'https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400' },
    { 'name': 'Mechanical Keyboard', 'description': 'TKL layout mechanical keyboard with tactile switches and RGB backlight.', 'price': 3499, 'category': 'Electronics', 'stock': 15, 'image_url': 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=400' },
    { 'name': 'Yoga Mat', 'description': 'Non-slip 6mm thick TPE yoga and exercise mat with carry strap.', 'price': 999, 'category': 'Sports', 'stock': 35, 'image_url': 'https://images.unsplash.com/photo-1601925228869-9e3c47bb2c3b?w=400' },
    { 'name': 'Desk Lamp', 'description': 'LED desk lamp with touch dimmer control and USB charging port.', 'price': 1299, 'category': 'Home', 'stock': 50, 'image_url': 'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400' },
]


class Command(BaseCommand):
    help = 'Seeds the database with sample products and creates an admin user'

    def handle(self, *args, **kwargs):
        # Create categories + products
        Product.objects.all().delete()
        Category.objects.all().delete()

        for item in SAMPLE_PRODUCTS:
            category, _ = Category.objects.get_or_create(name=item['category'])
            p = Product.objects.create(
                name=item['name'],
                description=item['description'],
                price=item['price'],
                category=category,
                stock=item['stock'],
                external_image_url=item['image_url'],
            )

        self.stdout.write(self.style.SUCCESS(f'✅ {len(SAMPLE_PRODUCTS)} products seeded'))

        # Create admin user
        if not User.objects.filter(username='admin@store.com').exists():
            User.objects.create_superuser(
                username='admin@store.com',
                email='admin@store.com',
                password='admin123',
                first_name='Admin',
            )
            self.stdout.write(self.style.SUCCESS('✅ Admin user created: admin@store.com / admin123'))
        else:
            self.stdout.write('Admin user already exists')

        self.stdout.write(self.style.SUCCESS('Done! Run "python manage.py runserver" to start.'))
