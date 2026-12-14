from django.db import models
from django.conf import settings
from orders.models import Order
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required



class DeliveryPartner(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    phone = models.CharField(max_length=15)
    vehicle_number = models.CharField(max_length=20)
    vehicle_type = models.CharField(max_length=50)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    


class Delivery(models.Model):

    DELIVERY_STATUS = [
        ('Assigned', 'Assigned'),
        ('Accepted', 'Accepted'),
        ('Picked Up', 'Picked Up'),
        ('On The Way', 'On The Way'),
        ('Delivered', 'Delivered'),
    ]

    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name='delivery'
    )
    delivery_partner = models.ForeignKey(
        DeliveryPartner,
        on_delete=models.CASCADE,
        related_name='deliveries'
    )
    status = models.CharField(
        max_length=20,
        choices=DELIVERY_STATUS,
        default='Assigned'
    )
    current_latitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True
    )
    current_longitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True
    )
    assigned_at = models.DateTimeField(auto_now_add=True)
    delivered_at = models.DateTimeField(null=True, blank=True)

def __str__(self):
        return f"Delivery for Order {self.order.id}"
@login_required
def delivery_dashboard(request):
    try:
        partner = DeliveryPartner.objects.get(user=request.user)
    except DeliveryPartner.DoesNotExist:
        return redirect('home')

    deliveries = Delivery.objects.filter(
        delivery_partner=partner
    ).select_related('order', 'order__customer', 'order__restaurant')

    return render(request, 'delivery/dashboard.html', {
        'partner': partner,
        'deliveries': deliveries,
    })