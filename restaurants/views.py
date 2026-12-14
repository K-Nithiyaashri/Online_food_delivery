from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Restaurant, FoodItem, CartItem, RestaurantReview, Favorite, ComboOffer, ComboCartItem
from orders.models import Order
from django.db.models import Avg, Q



def restaurant_list(request):
    search = request.GET.get('search', '')

    restaurants = Restaurant.objects.annotate(
        average_rating=Avg('reviews__rating')
    ).filter(name__icontains=search)

    return render(request, 'restaurants/restaurant_list.html', {
        'restaurants': restaurants,
        'search': search,
    })



@login_required
def restaurant_menu(request, restaurant_id):

    restaurant = get_object_or_404(Restaurant, id=restaurant_id)

    food_items = FoodItem.objects.filter(
        restaurant=restaurant,
        is_available=True
    )

    # Filter by food type
    veg_items = food_items.filter(food_type='Veg')
    non_veg_items = food_items.filter(food_type='Non-Veg')

    # Filter by food category
    meals_items = food_items.filter(category='Meals')
    juice_items = food_items.filter(category='Juices')
    beverages_items = food_items.filter(category='Beverages')

    reviews = RestaurantReview.objects.filter(
        restaurant=restaurant
    ).select_related('user').order_by('-created_at')

    average_rating = reviews.aggregate(
        average=Avg('rating')
    )['average']

    has_ordered = Order.objects.filter(
        customer=request.user,
        restaurant=restaurant,
        status='Delivered'
    ).exists()

    return render(request, 'restaurants/restaurant_menu.html', {
        'restaurant': restaurant,
        'food_items': food_items,
        'veg_items': veg_items,
        'non_veg_items': non_veg_items,
        'meals_items': meals_items,
        'juice_items': juice_items,
        'beverages_items': beverages_items,
        'reviews': reviews,
        'average_rating': average_rating,
        'has_ordered': has_ordered,
    })

@login_required
def add_to_cart(request, food_id):
    if request.method == 'POST':
        food = get_object_or_404(
            FoodItem,
            id=food_id,
            is_available=True
        )

        cart_item, created = CartItem.objects.get_or_create(
            user=request.user,
            food_item=food
        )

        if not created:
            cart_item.quantity += 1
            cart_item.save()

        return redirect('view_cart')

    return redirect('restaurant_menu', restaurant_id=get_object_or_404(
        FoodItem, id=food_id
    ).restaurant.id)
@login_required
def add_combo_to_cart(request, combo_id):

    if request.method == 'POST':

        combo = get_object_or_404(
            ComboOffer,
            id=combo_id,
            is_active=True
        )

        combo_cart_item, created = ComboCartItem.objects.get_or_create(
            user=request.user,
            combo_offer=combo
        )

        if not created:
            combo_cart_item.quantity += 1
            combo_cart_item.save()

        return redirect('view_cart')

    return redirect('home')


@login_required
def view_cart(request):

    cart_items = CartItem.objects.filter(
        user=request.user
    ).select_related('food_item', 'food_item__restaurant')

    combo_cart_items = ComboCartItem.objects.filter(
        user=request.user
    ).select_related('combo_offer', 'combo_offer__restaurant')

    food_total = sum(
        item.food_item.price * item.quantity
        for item in cart_items
    )

    combo_total = sum(
        item.combo_offer.offer_price * item.quantity
        for item in combo_cart_items
    )

    total = food_total + combo_total

    return render(request, 'restaurants/cart.html', {
        'cart_items': cart_items,
        'combo_cart_items': combo_cart_items,
        'total': total,
    })


@login_required
def remove_from_cart(request, item_id):
    if request.method == 'POST':
        cart_item = get_object_or_404(
            CartItem,
            id=item_id,
            user=request.user
        )
        cart_item.delete()

    return redirect('view_cart')
@login_required
def update_combo_cart(request, item_id):

    if request.method == 'POST':

        item = get_object_or_404(
            ComboCartItem,
            id=item_id,
            user=request.user
        )

        action = request.POST.get('action')

        if action == 'increase':
            item.quantity += 1
            item.save()

        elif action == 'decrease':
            if item.quantity > 1:
                item.quantity -= 1
                item.save()
            else:
                item.delete()

    return redirect('view_cart')
@login_required
def remove_combo_from_cart(request, item_id):

    if request.method == 'POST':

        item = get_object_or_404(
            ComboCartItem,
            id=item_id,
            user=request.user
        )

        item.delete()

    return redirect('view_cart')
def home(request):

    search = request.GET.get('search', '').strip()
    category = request.GET.get('category', '').strip()

    # Popular Restaurants
    restaurants = Restaurant.objects.annotate(
        average_rating=Avg('reviews__rating')
    )[:8]

    # Available Food Items
    food_items = FoodItem.objects.filter(
        is_available=True
    )

    # Search Filter
    if search:
        food_items = food_items.filter(
            Q(name__icontains=search) |
            Q(description__icontains=search) |
            Q(restaurant__name__icontains=search)
        )

    # Category Filter
    if category:
        food_items = food_items.filter(
            category__iexact=category
        )

    # Burger category - KFC only (existing condition)
    if category.lower() == 'burger':
        food_items = food_items.filter(
            restaurant__name__iexact='KFC'
        )

    # Popular Food Items
    popular_foods = FoodItem.objects.filter(
        is_available=True
    ).order_by('id')[:5]

    # Active Combo Offers
    combo_offers = ComboOffer.objects.filter(
        is_active=True
    ).select_related(
        'restaurant'
    ).prefetch_related(
        'combo_items__food_item'
    )

    # Context
    context = {
        'restaurants': restaurants,
        'food_items': food_items,
        'popular_foods': popular_foods,
        'search': search,
        'category': category,
        'combo_offers': combo_offers,
    }

    return render(
        request,
        'restaurants/home.html',
        context
    )

@login_required
def update_cart(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(
            CartItem, id=item_id, user=request.user
        )

        action = request.POST.get('action')

        if action == 'increase':
            item.quantity += 1
            item.save()

        elif action == 'decrease':
            if item.quantity > 1:
                item.quantity -= 1
                item.save()
            else:
                item.delete()

    return redirect('view_cart')
@login_required
def add_review(request, restaurant_id):
    restaurant = get_object_or_404(
        Restaurant,
        id=restaurant_id
    )

    # Check whether the customer has a delivered order
    has_ordered = Order.objects.filter(
        customer=request.user,
        restaurant=restaurant,
        status='Delivered'
    ).exists()

    if not has_ordered:
        return redirect('restaurant_menu', restaurant_id=restaurant.id)

    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '').strip()

        if (
            not rating
            or not rating.isdigit()
            or int(rating) not in range(1, 6)
            or not comment
        ):
            return redirect(
                'restaurant_menu',
                restaurant_id=restaurant.id
            )

        review, created = RestaurantReview.objects.get_or_create(
            user=request.user,
            restaurant=restaurant,
            defaults={
                'rating': int(rating),
                'comment': comment
            }
        )

        if not created:
            review.rating = int(rating)
            review.comment = comment
            review.save()

    return redirect('restaurant_menu', restaurant_id=restaurant.id)
@login_required
def edit_review(request, review_id):
    review = get_object_or_404(
        RestaurantReview,
        id=review_id,
        user=request.user
    )

    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '').strip()

        if (
            rating
            and rating.isdigit()
            and int(rating) in range(1, 6)
            and comment
        ):
            review.rating = int(rating)
            review.comment = comment
            review.save()

            return redirect(
                'restaurant_menu',
                restaurant_id=review.restaurant.id
            )

    return render(request, 'restaurants/edit_review.html', {
        'review': review
    })
@login_required
def delete_review(request, review_id):
    if request.method == 'POST':
        review = get_object_or_404(
            RestaurantReview,
            id=review_id,
            user=request.user
        )

        restaurant_id = review.restaurant.id
        review.delete()

        return redirect(
            'restaurant_menu',
            restaurant_id=restaurant_id
        )

    return redirect('home')
@login_required
def add_to_favorites(request, food_id):
    if request.method == 'POST':
        food = get_object_or_404(FoodItem, id=food_id)

        Favorite.objects.get_or_create(
            user=request.user,
            food_item=food
        )

    return redirect(
        'restaurant_menu',
        restaurant_id=food.restaurant.id
    )
@login_required
def view_favorites(request):
    favorites = Favorite.objects.filter(
        user=request.user
    ).select_related('food_item', 'food_item__restaurant')

    return render(request, 'restaurants/favorites.html', {
        'favorites': favorites
    })
@login_required
def remove_from_favorites(request, favorite_id):
    if request.method == 'POST':
        favorite = get_object_or_404(
            Favorite,
            id=favorite_id,
            user=request.user
        )
        favorite.delete()

    return redirect('view_favorites')
def special_offers(request):
    combo_offers = ComboOffer.objects.filter(
        is_active=True
    ).select_related('restaurant').prefetch_related(
        'combo_items__food_item'
    )

    return render(
        request,
        'restaurants/special_offers.html',
        {'combo_offers': combo_offers}
    )
