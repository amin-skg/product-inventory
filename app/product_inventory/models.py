# Create your models here.

from django.db import models


# class ProductManager(models.Manager):
#     pass


class Product(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=100)
    price_per_unit = models.DecimalField(max_digits=7, decimal_places=2)
    current_stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # objects = ProductManager()
    objects = models.Manager()

    class Meta:
        db_table = 'inventory_products'
