from rest_framework.decorators import api_view
from rest_framework.response import Response

from product_inventory.models import Product
from product_inventory.serializers import ProductListViewSerializer
from product_inventory.utils import create_api_response


@api_view(['GET'])
def get_all_inventory_products(request):
    products = Product.objects.all()
    serializer = ProductListViewSerializer(products, many=True)
    api_response = create_api_response(True, 'Products retrieved successfully', 200, serializer.data)
    return Response(api_response.data)
