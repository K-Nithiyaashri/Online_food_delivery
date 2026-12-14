from django.urls import path
from . import views

urlpatterns = [
    path('', views.restaurant_list, name='restaurant_list'),

    path(
        '<int:restaurant_id>/',
        views.restaurant_menu,
        name='restaurant_menu'
    ),

    path(
        'add-to-cart/<int:food_id>/',
        views.add_to_cart,
        name='add_to_cart'
    ),

    path('cart/', views.view_cart, name='view_cart'),

    path(
        'remove-from-cart/<int:item_id>/',
        views.remove_from_cart,
        name='remove_from_cart'
    ),

    path('home/', views.home, name='home'),

    path(
        'update-cart/<int:item_id>/',
        views.update_cart,
        name='update_cart'
    ),
    path(
    'add-combo-to-cart/<int:combo_id>/',
    views.add_combo_to_cart,
    name='add_combo_to_cart'
),
    path(
    'update-combo-cart/<int:item_id>/',
    views.update_combo_cart,
    name='update_combo_cart'
),

path(
    'remove-combo-from-cart/<int:item_id>/',
    views.remove_combo_from_cart,
    name='remove_combo_from_cart'
),

    path(
        'review/<int:restaurant_id>/',
        views.add_review,
        name='add_review'
    ),

    path(
        'edit-review/<int:review_id>/',
        views.edit_review,
        name='edit_review'
    ),

    path(
        'delete-review/<int:review_id>/',
        views.delete_review,
        name='delete_review'
    ),

    path(
        'add-to-favorites/<int:food_id>/',
        views.add_to_favorites,
        name='add_to_favorites'
    ),
path('special-offers/', views.special_offers, name='special_offers'),
    path('favorites/', views.view_favorites, name='view_favorites'),

    path(
        'remove-favorite/<int:favorite_id>/',
        views.remove_from_favorites,
        name='remove_from_favorites'
    ),
]