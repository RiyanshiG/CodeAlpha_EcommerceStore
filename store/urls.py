from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),

    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:pk>/', views.add_to_cart_view, name='add_to_cart'),
    path('cart/update/<int:pk>/', views.update_cart_view, name='update_cart'),
    path('cart/remove/<int:pk>/', views.remove_from_cart_view, name='remove_from_cart'),

    path('checkout/', views.checkout_view, name='checkout'),
    path('order/success/<int:pk>/', views.order_success, name='order_success'),
    path('orders/', views.my_orders, name='my_orders'),

    path('manage/', views.admin_dashboard, name='admin_dashboard'),
    path('manage/product/add/', views.admin_product_form, name='admin_product_add'),
    path('manage/product/<int:pk>/edit/', views.admin_product_form, name='admin_product_edit'),
    path('manage/product/<int:pk>/delete/', views.admin_product_delete, name='admin_product_delete'),
    path('manage/order/<int:pk>/status/', views.admin_order_status, name='admin_order_status'),
]
