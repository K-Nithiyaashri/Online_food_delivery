from django.contrib import admin
from .models import Restaurant, FoodItem, CartItem, RestaurantReview, Favorite, ComboOffer, ComboOfferItem

admin.site.register(Restaurant)
admin.site.register(FoodItem)
admin.site.register(CartItem)
admin.site.register(RestaurantReview)
admin.site.register(Favorite)
class ComboOfferItemInline(admin.TabularInline):
    model = ComboOfferItem
    extra = 1


@admin.register(ComboOffer)
class ComboOfferAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'restaurant',
        'offer_price',
        'is_active',
    )

    list_filter = ('restaurant', 'is_active')
    search_fields = ('name', 'restaurant__name')
    inlines = [ComboOfferItemInline]