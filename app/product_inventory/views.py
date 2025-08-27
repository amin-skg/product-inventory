from django.core.exceptions import ObjectDoesNotExist
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product
from .serializers import (ProductRequestSerializer,
                          ProductListViewSerializer,
                          ProductDetailsSerializer,
                          ApiResponseSerializer)


def create_api_response(success, message, status_code, data=None):
    response_data = {
        'success': success,
        'message': message,
        'status_code': status_code
    }
    if data is not None:
        response_data['data'] = data
    return ApiResponseSerializer(response_data)


def create_inventory_product(request):
    serializer = ProductRequestSerializer(data=request.data)
    if serializer.is_valid():
        product = serializer.save()
        response_serializer = ProductDetailsSerializer(product)
        api_response = create_api_response(True, 'Product created successfully', 201, response_serializer.data)
        return Response(api_response.data, status=201)
    api_response = create_api_response(False, 'Validation failed', 400, serializer.errors)
    return Response(api_response.data, status=400)


def get_all_inventory_products(request):
    products = Product.objects.all()
    serializer = ProductListViewSerializer(products, many=True)
    api_response = create_api_response(True, 'Products retrieved successfully', 200, serializer.data)
    return Response(api_response.data)


def get_inventory_product_details(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        serializer = ProductDetailsSerializer(product)
        api_response = create_api_response(True, 'Product retrieved successfully', 200, serializer.data)
        return Response(api_response.data)
    except ObjectDoesNotExist:
        api_response = create_api_response(False, 'Product not found', 404)
        return Response(api_response.data, status=404)


def update_inventory_product_details(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        serializer = ProductRequestSerializer(data=request.data, instance=product)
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


def delete_inventory_product(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        product.delete()
        api_response = create_api_response(True, 'Product deleted successfully', 204)
        return Response(api_response.data, status=204)
    except ObjectDoesNotExist:
        api_response = create_api_response(False, 'Product not found', 404)
        return Response(api_response.data, status=404)


@api_view(['GET', 'POST'])
def products_handler(request):
    if request.method == 'GET':
        return get_all_inventory_products(request)
    elif request.method == 'POST':
        return create_inventory_product(request)
    return None


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def product_detail_handler(request, product_id):
    if request.method == 'GET':
        return get_inventory_product_details(request, product_id)
    elif request.method == 'PUT':
        return update_inventory_product_details(request, product_id)
    elif request.method == 'PATCH':
        return partial_update_inventory_product(request, product_id)
    elif request.method == 'DELETE':
        return delete_inventory_product(request, product_id)
    return None
