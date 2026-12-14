# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.http import JsonResponse
from django.conf import settings


from restaurants.models import CartItem, ComboCartItem, Restaurant
from .models import Order, OrderItem, Payment, ComboOrderItem
import random
from django.urls import reverse
from django.utils import timezone




@login_required
def checkout(request):

    cart_items = CartItem.objects.filter(
        user=request.user
    ).select_related(
        'food_item',
        'food_item__restaurant'
    )

    combo_cart_items = ComboCartItem.objects.filter(
        user=request.user
    ).select_related(
        'combo_offer',
        'combo_offer__restaurant'
    )

    if not cart_items.exists() and not combo_cart_items.exists():
        messages.warning(request, "Your cart is empty!")
        return redirect('view_cart')

    food_total = sum(
        item.food_item.price * item.quantity
        for item in cart_items
    )

    combo_total = sum(
        item.combo_offer.offer_price * item.quantity
        for item in combo_cart_items
    )

    total = food_total + combo_total

    if request.method == 'POST':

        address = request.POST.get(
            'delivery_address', ''
        ).strip()

        if not address:
            messages.error(
                request,
                "Please enter delivery address."
            )
            return redirect('checkout')

        with transaction.atomic():

            restaurant_groups = {}

            # Group Food Items
            for item in cart_items:

                restaurant_id = item.food_item.restaurant_id

                restaurant_groups.setdefault(
                    restaurant_id, []
                )

                restaurant_groups[restaurant_id].append(
                    ('food', item)
                )

            # Group Combo Items
            for item in combo_cart_items:

                restaurant_id = item.combo_offer.restaurant_id

                restaurant_groups.setdefault(
                    restaurant_id, []
                )

                restaurant_groups[restaurant_id].append(
                    ('combo', item)
                )

            created_orders = []

            for restaurant_id, items in restaurant_groups.items():

                restaurant = Restaurant.objects.get(
                    id=restaurant_id
                )

                restaurant_total = 0

                for item_type, item in items:

                    if item_type == 'food':
                        restaurant_total += (
                            item.food_item.price * item.quantity
                        )

                    else:
                        restaurant_total += (
                            item.combo_offer.offer_price * item.quantity
                        )

                order = Order.objects.create(
                    customer=request.user,
                    restaurant=restaurant,
                    total_amount=restaurant_total,
                    delivery_address=address
                )

                for item_type, item in items:

                    if item_type == 'food':

                        OrderItem.objects.create(
                            order=order,
                            food_item=item.food_item,
                            quantity=item.quantity,
                            price=item.food_item.price
                        )

                    else:

                        ComboOrderItem.objects.create(
                            order=order,
                            combo_offer=item.combo_offer,
                            combo_name=item.combo_offer.name,
                            quantity=item.quantity,
                            price=item.combo_offer.offer_price
                        )

                created_orders.append(order)

            # Combined Payment
            payment = Payment.objects.create(
                order=created_orders[0],
                amount=total
            )

            payment.orders.set(created_orders)

            # Clear both carts
            cart_items.delete()
            combo_cart_items.delete()

        return redirect(
            'payment_page',
            order_id=created_orders[0].id
        )

    return render(request, 'orders/checkout.html', {
        'cart_items': cart_items,
        'combo_cart_items': combo_cart_items,
        'total': total
    })


@login_required
def cancel_order(request, order_id):

    if request.method == 'POST':

        order = get_object_or_404(
            Order,
            id=order_id,
            customer=request.user
        )

        if order.status in ['Pending', 'Accepted']:

            order.status = 'Cancelled'
            order.save()

            messages.success(
                request,
                "Order cancelled successfully!"
            )

        else:

            messages.error(
                request,
                "This order cannot be cancelled now."
            )

    return redirect('my_orders')


@login_required
def my_orders(request):

    orders = Order.objects.filter(
        customer=request.user
    ).prefetch_related(
        'items',
        'items__food_item',
        'combo_items',
        'combo_items__combo_offer',
        'combo_items__combo_offer__combo_items',
        'combo_items__combo_offer__combo_items__food_item'
    ).select_related(
        'restaurant'
    ).order_by('-created_at')

    status_steps = [
        'Pending',
        'Accepted',
        'Preparing',
        'Ready',
        'Out for Delivery',
        'Delivered'
    ]

    for order in orders:
        if order.status in status_steps:
            order.status_index = status_steps.index(order.status)
        else:
            order.status_index = -1

    return render(request, 'orders/my_orders.html', {
        'orders': orders,
        'status_steps': status_steps,
    })


def admin_dashboard(request):

    if not request.user.is_staff:
        return redirect('home')

    total_orders = Order.objects.count()

    total_customers = Order.objects.values(
        'customer'
    ).distinct().count()

    total_revenue = sum(
        Order.objects.filter(
            status='Delivered'
        ).values_list(
            'total_amount',
            flat=True
        )
    )

    return render(request, 'orders/admin_dashboard.html', {
        'total_orders': total_orders,
        'total_customers': total_customers,
        'total_revenue': total_revenue,
    })


@login_required
def manage_orders(request):

    if not request.user.is_staff:
        return redirect('home')

    orders = Order.objects.all().order_by('-created_at')

    if request.method == 'POST':

        order_id = request.POST.get('order_id')
        new_status = request.POST.get('status')

        order = get_object_or_404(
            Order,
            id=order_id
        )

        valid_statuses = dict(Order.STATUS_CHOICES)

        if new_status in valid_statuses:

            order.status = new_status
            order.save()

        return redirect('manage_orders')

    return render(request, 'orders/manage_orders.html', {
    'orders': orders,
    'status_choices': Order.STATUS_CHOICES,
})


@login_required
def admin_order_detail(request, order_id):

    if not request.user.is_staff:
        return redirect('home')

    order = get_object_or_404(
        Order.objects.prefetch_related(
            'items__food_item'
        ),
        id=order_id
    )

    return render(request, 'orders/admin_order_detail.html', {
        'order': order
    })

@login_required
def create_payment(request, order_id):

    if request.method != 'POST':
        return JsonResponse(
            {'error': 'Invalid request'},
            status=405
        )

    order = get_object_or_404(
        Order,
        id=order_id,
        customer=request.user
    )

    payment = get_object_or_404(
        Payment,
        order=order
    )

    # Calculate total from all restaurant orders
    combined_orders = payment.orders.filter(
        customer=request.user
    )

    combined_total = sum(
        combined_orders.values_list(
            'total_amount',
            flat=True
        )
    )

    if combined_orders.exists():
        payment.amount = combined_total
    else:
        payment.amount = order.total_amount

    payment.save()

    return JsonResponse({
        'status': 'success',
        'redirect_url': reverse(
            'demo_qr_payment',
            args=[order.id]
        )
    })


@login_required
def demo_qr_payment(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        customer=request.user
    )

    payment = get_object_or_404(
        Payment,
        order=order
    )

    if payment.status == 'Success':
        return redirect(
            'order_success',
            order_id=order.id
        )

    if request.method == 'POST':

        mobile = request.POST.get('mobile', '').strip()

        if not mobile.isdigit() or len(mobile) != 10:
            return render(
                request,
                'orders/demo_qr_payment.html',
                {
                    'order': order,
                    'payment': payment,
                    'error': 'Enter a valid 10-digit mobile number.'
                }
            )

        otp = str(random.randint(100000, 999999))

        request.session[f'demo_otp_{order.id}'] = otp
        request.session[f'demo_mobile_{order.id}'] = mobile

        return render(
            request,
            'orders/demo_qr_payment.html',
            {
                'order': order,
                'payment': payment,
                'otp': otp,
                'mobile': mobile
            }
        )

    return render(
        request,
        'orders/demo_qr_payment.html',
        {
            'order': order,
            'payment': payment
        }
    )



@login_required
def verify_payment(request):

    if request.method != 'POST':
        return JsonResponse(
            {'status': 'failed'},
            status=405
        )

    order_id = request.POST.get('order_id')
    entered_otp = request.POST.get('otp')

    order = get_object_or_404(
        Order,
        id=order_id,
        customer=request.user
    )

    payment = get_object_or_404(
        Payment,
        order=order
    )

    saved_otp = request.session.get(
        f'demo_otp_{order.id}'
    )

    if not saved_otp or entered_otp != saved_otp:
        return JsonResponse({
            'status': 'failed',
            'message': 'Invalid OTP. Please try again.'
        }, status=400)

    with transaction.atomic():

        payment.status = 'Success'
        payment.save()

        payment.orders.filter(
            customer=request.user
        ).update(status='Pending')

    request.session.pop(f'demo_otp_{order.id}', None)

    return JsonResponse({
        'status': 'success',
        'redirect_url': reverse(
            'order_success',
            args=[order.id]
        )
    })


@login_required
def order_success(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        customer=request.user
    )

    payment = get_object_or_404(
        Payment,
        order=order,
        status='Success'
    )

    orders = payment.orders.filter(
        customer=request.user
    ).select_related('restaurant')

    return render(request, 'orders/order_success.html', {
        'orders': orders,
        'payment': payment
    })


@login_required
def payment_page(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        customer=request.user
    )

    payment = get_object_or_404(
        Payment,
        order=order
    )

    return render(request, 'orders/payment.html', {
        'order': order,
        'payment': payment
    })








