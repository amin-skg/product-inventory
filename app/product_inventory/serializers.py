from rest_framework import serializers

from .models import Product


class ApiResponseSerializer(serializers.Serializer):
    success = serializers.BooleanField()
    message = serializers.CharField()
    status_code = serializers.IntegerField()
    data = serializers.JSONField(required=False)


class ProductRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['name', 'description', 'category', 'price_per_unit', 'current_stock']
        extra_kwargs = {
            'name': {'required': True, 'allow_blank': False},
            'description': {'required': False, 'allow_blank': True},
            'current_stock': {'min_value': 0, 'max_value': 10000},
            'category': {'required': True, 'allow_blank': False},
        }

    def create(self, validated_data):
        validated_data['is_active'] = validated_data.get('current_stock', 0) > 0
        return super().create(validated_data)

    def update(self, instance, validated_data):
        if 'current_stock' in validated_data:
            validated_data['is_active'] = validated_data['current_stock'] > 0
        return super().update(instance, validated_data)


class ProductListViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'category', 'price_per_unit', 'current_stock']
        read_only_fields = ['id', 'name', 'description', 'category', 'price_per_unit', 'current_stock']


class ProductDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ['id', 'name', 'description', 'category', 'price_per_unit', 'current_stock', 'is_active',
                            'created_at', 'updated_at']
