from django.core.exceptions import ObjectDoesNotExist
from rest_framework.decorators import api_view
from rest_framework.response import Response

from product_inventory.models import Product
from product_inventory.serializers import ProductDetailsSerializer, ProductRequestSerializer
from product_inventory.utils import create_api_response


@api_view(['PATCH'])
def partial_update_inventory_product(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        serializer = ProductRequestSerializer(data=request.data, instance=product, partial=True)
        if serializer.is_valid():
            product = serializer.save()
            response_serializer = ProductDetailsSerializer(product)
            api_response = create_api_response(True, 'Product updated successfully', 200, response_serializer.data)
            return Response(api_response.data)
        api_response = create_api_response(False, 'Validation failed', 400, serializer.errors)
        return Response(api_response.data, status=400)
    except ObjectDoesNotExist:
        api_response = create_api_response(False, 'Product not found', 404)
        return Response(api_response.data, status=404)
