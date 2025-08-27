from product_inventory.serializers import ApiResponseSerializer


def create_api_response(success, message, status_code, data=None):
    response_data = {
        'success': success,
        'message': message,
        'status_code': status_code
    }
    if data is not None:
        response_data['data'] = data
    return ApiResponseSerializer(response_data)
