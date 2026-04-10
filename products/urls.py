from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.shop_products, name='shop_products'),
    path('admin-panel/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/create/', views.product_create, name='product_create'),
    path('admin-panel/<int:pk>/edit/', views.product_edit, name='product_edit'),
    path('admin-panel/<int:pk>/delete/', views.product_delete, name='product_delete'),
    path('admin-panel/orders/', views.admin_orders, name='admin_orders'),
    path('admin-panel/orders/<int:pk>/update/', views.admin_order_update, name='admin_order_update'),
]
