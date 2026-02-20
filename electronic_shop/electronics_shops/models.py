from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal

class Device(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    brand = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    # discount as percentage (0-100). price is treated as original price.
    discount_percent = models.PositiveSmallIntegerField(
        default=0, validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    category = models.CharField(max_length=50)
    stock_count = models.PositiveIntegerField(default=0)
    # Allow warranty to be optional in forms; keep as DateField but nullable.
    warranty_months = models.DateField(null=True, blank=True)
    power = models.PositiveIntegerField(default=0)
    color = models.CharField(max_length=20)
    image = models.ImageField(upload_to="device_image",  null=True)
    is_available = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Device name: {self.name} -> Device price: {self.price}$"

    @property
    def has_discount(self):
        return bool(self.discount_percent and self.discount_percent > 0)

    @property
    def discounted_price(self):
        """
        Returns the price after applying discount_percent. If no discount, returns original price.
        """
        if not self.has_discount:
            return self.price
        multiplier = (Decimal(100) - Decimal(self.discount_percent)) / Decimal(100)
        return (self.price * multiplier).quantize(Decimal('0.01'))