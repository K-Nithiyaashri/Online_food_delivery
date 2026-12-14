from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.delivery_dashboard, name='delivery_dashboard'),
    path(
    'update-status/<int:delivery_id>/',
    views.update_delivery_status,
    name='update_delivery_status'
),
path(
    'completed-deliveries/',
    views.completed_deliveries,
    name='completed_deliveries'
),
path(
    'update-availability/',
    views.update_availability,
    name='update_availability'
),
path(
    'manage-partners/',
    views.manage_delivery_partners,
    name='manage_delivery_partners'
),
path(
    'assign-delivery/',
    views.assign_delivery,
    name='assign_delivery'
),
]