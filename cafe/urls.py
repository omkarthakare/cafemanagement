from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r'menu', views.MenuItemViewSet, basename='api-menu')
router.register(r'orders', views.CafeOrderViewSet, basename='api-orders')

urlpatterns = [
    path('', views.menu_list, name='menu_list'),
    path('menu/add/', views.menu_create, name='menu_create'),
    path('menu/<int:pk>/edit/', views.menu_update, name='menu_update'),
    path('menu/<int:pk>/delete/', views.menu_delete, name='menu_delete'),
    path('orders/', views.order_list, name='order_list'),
    path('orders/<int:pk>/status/', views.order_update_status, name='order_update_status'),
    path('api/', include(router.urls)),
]
