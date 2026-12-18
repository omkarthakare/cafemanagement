from rest_framework import serializers
from .models import CafeOrder, MenuItem


class MenuItemSerializer(serializers.ModelSerializer):
    diet_type_display = serializers.CharField(source='get_diet_type_display', read_only=True)
    category_display = serializers.CharField(source='get_category_display', read_only=True)

    class Meta:
        model = MenuItem
        fields = [
            'id',
            'name',
            'price',
            'diet_type',
            'diet_type_display',
            'category',
            'category_display',
            'description',
            'is_available',
            'created_at',
        ]


class CafeOrderSerializer(serializers.ModelSerializer):
    item_name = serializers.CharField(source='menu_item.name', read_only=True)
    item_diet_type = serializers.CharField(source='menu_item.diet_type', read_only=True)
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = CafeOrder
        fields = [
            'id',
            'customer_name',
            'table_number',
            'menu_item',
            'item_name',
            'item_diet_type',
            'quantity',
            'total_price',
            'status',
            'ordered_at',
        ]
