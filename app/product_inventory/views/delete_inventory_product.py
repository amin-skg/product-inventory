from django.core.exceptions import ObjectDoesNotExist
from rest_framework.decorators import api_view
from rest_framework.response import Response

from product_inventory.models import Product
from product_inventory.utils import create_api_response


@api_view(['DELETE'])
def delete_inventory_product(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        product.delete()
        api_response = create_api_response(True, 'Product deleted successfully', 204)
        return Response(api_response.data, status=204)
    except ObjectDoesNotExist:
        api_response = create_api_response(False, 'Product not found', 404)
        return Response(api_response.data, status=404)
