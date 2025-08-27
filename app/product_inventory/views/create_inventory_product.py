from rest_framework.decorators import api_view
from rest_framework.response import Response

from product_inventory.serializers import ProductRequestSerializer, ProductDetailsSerializer
from product_inventory.utils import create_api_response


@api_view(['POST'])
def create_inventory_product(request):
    serializer = ProductRequestSerializer(data=request.data)
    if serializer.is_valid():
        product = serializer.save()
        response_serializer = ProductDetailsSerializer(product)
        api_response = create_api_response(True, 'Product created successfully', 201, response_serializer.data)
        return Response(api_response.data, status=201)
    api_response = create_api_response(False, 'Validation failed', 400, serializer.errors)
    return Response(api_response.data, status=400)
