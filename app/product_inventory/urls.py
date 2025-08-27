from django.urls import path

from product_inventory.views.create_inventory_product import create_inventory_product
from product_inventory.views.delete_inventory_product import delete_inventory_product
from product_inventory.views.get_all_inventory_products import get_all_inventory_products
from product_inventory.views.get_inventory_product_details import get_inventory_product_details
from product_inventory.views.partial_update_inventory_product import partial_update_inventory_product
from product_inventory.views.update_inventory_product_details import update_inventory_product_details

urlpatterns = [
    path('create-product/', create_inventory_product, name="create_inventory_product"),
    path('get-all-products/', get_all_inventory_products, name="get_all_inventory_products"),
    path('get-product/<int:product_id>/', get_inventory_product_details, name="get_inventory_product_details"),
    path('update-product/<int:product_id>/', update_inventory_product_details, name="update_inventory_product_details"),
    path('patch-product/<int:product_id>/', partial_update_inventory_product, name="partial_update_inventory_product"),
    path('delete-product/<int:product_id>/', delete_inventory_product, name="delete_inventory_product")
]
