

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import DeliveryPartner, Delivery
from django.shortcuts import get_object_or_404
from orders.models import Order
from django.contrib import messages
from django.utils import timezone


@login_required
def delivery_dashboard(request):
    try:
        partner = DeliveryPartner.objects.get(user=request.user)
    except DeliveryPartner.DoesNotExist:
        return redirect('home')

    deliveries = Delivery.objects.filter(
        delivery_partner=partner
    ).select_related(
        'order',
        'order__customer',
        'order__restaurant'
    )

    return render(request, 'delivery/dashboard.html', {
        'partner': partner,
        'deliveries': deliveries,
    })
@login_required
def update_delivery_status(request, delivery_id):
    if request.method == 'POST':
        delivery = get_object_or_404(
            Delivery,
            id=delivery_id,
            delivery_partner__user=request.user
        )

        new_status = request.POST.get('status')
        valid_statuses = dict(Delivery.DELIVERY_STATUS)

        if new_status in valid_statuses:
            delivery.status = new_status
            delivery.save()

            if new_status == 'Delivered':
                delivery.order.status = 'Delivered'
                delivery.order.save()

                delivery.delivered_at = timezone.now()
                delivery.save()

    return redirect('delivery_dashboard')
@login_required
def completed_deliveries(request):
    try:
        partner = DeliveryPartner.objects.get(user=request.user)
    except DeliveryPartner.DoesNotExist:
        return redirect('home')

    deliveries = Delivery.objects.filter(
        delivery_partner=partner,
        status='Delivered'
    ).select_related('order', 'order__restaurant')

    return render(request, 'delivery/completed_deliveries.html', {
        'deliveries': deliveries
    })
@login_required
def update_availability(request):
    if request.method == 'POST':
        try:
            partner = DeliveryPartner.objects.get(user=request.user)
        except DeliveryPartner.DoesNotExist:
            return redirect('home')

        partner.is_available = not partner.is_available
        partner.save()

    return redirect('delivery_dashboard')
@login_required
def manage_delivery_partners(request):
    if not request.user.is_staff:
        return redirect('home')

    partners = DeliveryPartner.objects.all().select_related('user')

    return render(request, 'delivery/manage_partners.html', {
        'partners': partners
    })


@login_required
def assign_delivery(request):
    if not request.user.is_staff:
        return redirect('home')

    partners = DeliveryPartner.objects.filter(is_available=True)

    if request.method == 'POST':
        order_id = request.POST.get('order_id')
        partner_id = request.POST.get('partner_id')

        order = get_object_or_404(Order, id=order_id)

        partner = get_object_or_404(
            DeliveryPartner,
            id=partner_id,
            is_available=True
        )

        delivery, created = Delivery.objects.update_or_create(
            order=order,
            defaults={
                'delivery_partner': partner,
                'status': 'Assigned'
            }
        )

        messages.success(
            request,
            f'Order #{order.id} assigned successfully!'
        )

        return redirect('assign_delivery')

    orders = Order.objects.exclude(
    status__in=['Delivered', 'Cancelled']
).filter(
    delivery__isnull=True
).select_related('customer', 'restaurant')

    return render(request, 'delivery/assign_delivery.html', {
        'orders': orders,
        'partners': partners
    })