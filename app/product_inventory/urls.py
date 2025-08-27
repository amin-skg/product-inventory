from django.urls import path
from product_inventory.views import products_handler, product_detail_handler

urlpatterns = [
    path('', products_handler, name="products_handler"),
    path('<int:product_id>/', product_detail_handler, name="product_detail_handler")
]
