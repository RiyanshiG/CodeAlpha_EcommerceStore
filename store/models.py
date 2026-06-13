from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self): return self.name

class Product(models.Model):
    name        = models.CharField(max_length=200)
    description = models.TextField()
    price       = models.DecimalField(max_digits=10, decimal_places=2)
    category    = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    image       = models.ImageField(upload_to='products/', blank=True, null=True)
    external_image_url = models.URLField(blank=True, null=True)
    stock       = models.PositiveIntegerField(default=0)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self): return self.name

    @property
    def image_url(self):
        if self.image:
            return self.image.url
        if self.external_image_url:
            return self.external_image_url
        return 'https://images.unsplash.com/photo-1560393464-5c69a73c5770?w=400'

class Order(models.Model):
    STATUS = [('pending','Pending'),('processing','Processing'),('shipped','Shipped'),('delivered','Delivered'),('cancelled','Cancelled')]
    user            = models.ForeignKey(User, on_delete=models.CASCADE)
    total_price     = models.DecimalField(max_digits=10, decimal_places=2)
    status          = models.CharField(max_length=20, choices=STATUS, default='pending')
    payment_method  = models.CharField(max_length=50, default='Cash on Delivery')
    # Shipping
    sh_name         = models.CharField(max_length=200)
    sh_street       = models.CharField(max_length=300)
    sh_city         = models.CharField(max_length=100)
    sh_state        = models.CharField(max_length=100)
    sh_zip          = models.CharField(max_length=20)
    created_at      = models.DateTimeField(auto_now_add=True)

    def __str__(self): return f"Order #{self.id} by {self.user.username}"

class OrderItem(models.Model):
    order    = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product  = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    name     = models.CharField(max_length=200)
    price    = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()
    image_url= models.URLField(blank=True)

    @property
    def subtotal(self): return self.price * self.quantity
