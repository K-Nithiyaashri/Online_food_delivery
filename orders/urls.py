from django.urls import path
from . import views

urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('my-orders/', views.my_orders, name='my_orders'),
    path(
    'cancel/<int:order_id>/',
    views.cancel_order,
    name='cancel_order'
),
path(
    'admin-dashboard/',
    views.admin_dashboard,
    name='admin_dashboard'
),
path('manage-orders/', views.manage_orders, name='manage_orders'),
path(
    'admin-order-detail/<int:order_id>/',
    views.admin_order_detail,
    name='admin_order_detail'
),
path('create-payment/<int:order_id>/', views.create_payment, name='create_payment'),

path('verify-payment/', views.verify_payment, name='verify_payment'),
path('payment/<int:order_id>/', views.payment_page, name='payment_page'),
path(
    'demo-qr-payment/<int:order_id>/',
    views.demo_qr_payment,
    name='demo_qr_payment'
),

path(
    'order-success/<int:order_id>/',
    views.order_success,
    name='order_success'
),

]