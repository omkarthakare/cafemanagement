from django.shortcuts import get_object_or_404, redirect, render
from rest_framework import viewsets

from .forms import CafeOrderForm, MenuItemForm
from .models import CafeOrder, MenuItem
from .serializers import CafeOrderSerializer, MenuItemSerializer


def menu_list(request):
    """Display cafe menu items with optional Veg/Non-Veg and search filters."""
    diet_filter = request.GET.get('diet', '').upper()
    query = request.GET.get('q', '').strip()

    items = MenuItem.objects.all()
    if diet_filter in (MenuItem.DIET_VEG, MenuItem.DIET_NON_VEG):
        items = items.filter(diet_type=diet_filter)
    if query:
        items = items.filter(name__icontains=query)

    context = {
        'items': items,
        'diet_filter': diet_filter,
        'query': query,
    }
    return render(request, 'cafe/menu_list.html', context)


def menu_create(request):
    """Create a new menu item."""
    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = MenuItemForm()
    return render(request, 'cafe/menu_form.html', {'form': form, 'title': 'Add Menu Item'})


def menu_update(request, pk):
    """Edit an existing menu item."""
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        form = MenuItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = MenuItemForm(instance=item)
    return render(request, 'cafe/menu_form.html', {'form': form, 'title': f'Edit {item.name}'})


def menu_delete(request, pk):
    """Delete a menu item after confirmation."""
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('menu_list')
    return render(request, 'cafe/menu_confirm_delete.html', {'item': item})


def order_list(request):
    """List cafe orders and handle new order creation."""
    if request.method == 'POST':
        form = CafeOrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('order_list')
    else:
        form = CafeOrderForm()

    orders = CafeOrder.objects.select_related('menu_item').all()
    return render(request, 'cafe/order_list.html', {'orders': orders, 'form': form})


def order_update_status(request, pk):
    """Update the status of an order via POST."""
    order = get_object_or_404(CafeOrder, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        valid_statuses = {choice[0] for choice in CafeOrder.STATUS_CHOICES}
        if new_status in valid_statuses:
            order.status = new_status
            order.save(update_fields=['status'])
    return redirect('order_list')


class MenuItemViewSet(viewsets.ModelViewSet):
    """REST API endpoint for cafe menu items."""

    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        diet_type = self.request.query_params.get('diet_type', '').upper()
        if diet_type in (MenuItem.DIET_VEG, MenuItem.DIET_NON_VEG):
            qs = qs.filter(diet_type=diet_type)
        return qs


class CafeOrderViewSet(viewsets.ModelViewSet):
    """REST API endpoint for cafe orders."""

    queryset = CafeOrder.objects.select_related('menu_item').all()
    serializer_class = CafeOrderSerializer
