from django.core.exceptions import ObjectDoesNotExist
from rest_framework.decorators import api_view
from rest_framework.response import Response

from product_inventory.models import Product
from product_inventory.serializers import ProductDetailsSerializer
from product_inventory.utils import create_api_response


@api_view(['GET'])
def get_inventory_product_details(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        serializer = ProductDetailsSerializer(product)
        api_response = create_api_response(True, 'Product retrieved successfully', 200, serializer.data)
        return Response(api_response.data)
    except ObjectDoesNotExist:
        api_response = create_api_response(False, 'Product not found', 404)
        return Response(api_response.data, status=404)
