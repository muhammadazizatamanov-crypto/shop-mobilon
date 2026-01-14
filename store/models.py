from django.db import models


class Product(models.Model):
    CATEGORY_PHONE = 'phone'
    CATEGORY_LAPTOP = 'laptop'
    CATEGORY_CHOICES = [
        (CATEGORY_PHONE, 'Phone'),
        (CATEGORY_LAPTOP, 'Laptop'),
    ]

    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
