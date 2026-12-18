from django.contrib import admin
from .models import CafeOrder, MenuItem


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'diet_type', 'category', 'is_available', 'created_at')
    list_filter = ('diet_type', 'category', 'is_available')
    search_fields = ('name', 'description')


@admin.register(CafeOrder)
class CafeOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'table_number', 'menu_item', 'quantity', 'status', 'ordered_at')
    list_filter = ('status', 'menu_item__diet_type')
    search_fields = ('customer_name', 'menu_item__name')
