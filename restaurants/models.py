from django.db import models
from django.conf import settings


class Restaurant(models.Model):

    name = models.CharField(max_length=100)
    description = models.TextField()
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    is_open = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class FoodItem(models.Model):

    CATEGORY_CHOICES = [
        ('Burger', 'Burger'),
        ('Sandwich', 'Sandwich'),
        ('Pizza', 'Pizza'),
        ('Biriyani', 'Biriyani'),
        ('Fried Rice', 'Fried Rice'),
        ('Snacks', 'Snacks'),
        ('Desserts', 'Desserts'),
        ('Beverages', 'Beverages'),
        ('Tiffin', 'Tiffin'),
        ('Meals', 'Meals'),
        ('Fast Food', 'Fast Food'),
        ('Rice', 'Rice'),
        ('Main Course', 'Main Course'),
        ('Indian Breads', 'Indian Breads'),
        ('Starters', 'Starters'),
        ('Sweets', 'Sweets'),
        ('Juices', 'Juices'),
        ('Cakes', 'Cakes'),
    ]

    FOOD_TYPE_CHOICES = [
        ('Veg', 'Veg'),
        ('Non-Veg', 'Non-Veg'),
    ]

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='food_items'
    )

    name = models.CharField(max_length=100)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    food_type = models.CharField(
        max_length=20,
        choices=FOOD_TYPE_CHOICES
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    image = models.ImageField(
        upload_to='food_images/',
        blank=True,
        null=True
    )

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class CartItem(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    food_item = models.ForeignKey(
        FoodItem,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.food_item.name}"

class ComboCartItem(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    combo_offer = models.ForeignKey(
        'ComboOffer',
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'combo_offer')

    def __str__(self):
        return f"{self.user} - {self.combo_offer.name}"


class RestaurantReview(models.Model):

    RATING_CHOICES = [
        (1, '1 Star'),
        (2, '2 Stars'),
        (3, '3 Stars'),
        (4, '4 Stars'),
        (5, '5 Stars'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    rating = models.IntegerField(
        choices=RATING_CHOICES
    )

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.restaurant.name} - {self.rating} Stars"


class Favorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    food_item = models.ForeignKey(
        FoodItem,
        on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'food_item')

    def __str__(self):
        return f"{self.user.username} - {self.food_item.name}"


class ComboOffer(models.Model):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='combo_offers'
    )
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)

    items = models.ManyToManyField(
        FoodItem,
        through='ComboOfferItem',
        related_name='combo_offers'
    )

    offer_price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(
        upload_to='combo_images/',
        blank=True,
        null=True
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def original_price(self):
        return sum(
            entry.food_item.price * entry.quantity
            for entry in self.combo_items.select_related('food_item').all()
        )

    @property
    def savings(self):
        return self.original_price - self.offer_price

    def __str__(self):
        return f"{self.restaurant.name} - {self.name}"


class ComboOfferItem(models.Model):
    combo = models.ForeignKey(
        'ComboOffer',
        on_delete=models.CASCADE,
        related_name='combo_items'
    )
    food_item = models.ForeignKey(
        FoodItem,
        on_delete=models.CASCADE
    )
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ('combo', 'food_item')

    def clean(self):
        from django.core.exceptions import ValidationError
        super().clean()

        if self.combo_id and self.food_item_id:
            if self.combo.restaurant_id != self.food_item.restaurant_id:
                raise ValidationError({
                    'food_item': 'Food item must belong to the selected restaurant.'
                })

    def __str__(self):
        return f"{self.food_item.name} x {self.quantity}"