from django.core.management.base import BaseCommand
from restaurants.models import Restaurant, FoodItem


class Command(BaseCommand):
    help = "Add Domino's Pizza menu"

    def handle(self, *args, **kwargs):

        restaurant = Restaurant.objects.get(name="Domino's Pizza")

        foods = [
            ("Margherita Pizza", "Pizza", "Veg", 99, "Classic pizza topped with mozzarella cheese and tomato sauce."),
            ("Double Cheese Margherita", "Pizza", "Veg", 199, "Pizza loaded with extra mozzarella cheese."),
            ("Farmhouse Pizza", "Pizza", "Veg", 249, "Pizza topped with capsicum, onion, tomato and mushrooms."),
            ("Peppy Paneer Pizza", "Pizza", "Veg", 259, "Pizza topped with paneer, capsicum and spicy seasoning."),
            ("Veg Extravaganza Pizza", "Pizza", "Veg", 299, "Loaded with assorted vegetables and extra cheese."),
            ("Mexican Green Wave Pizza", "Pizza", "Veg", 249, "Pizza with jalapenos, capsicum and Mexican herbs."),
            ("Fresh Veggie Pizza", "Pizza", "Veg", 179, "Pizza topped with fresh garden vegetables."),
            ("Cheese n Corn Pizza", "Pizza", "Veg", 179, "Sweet corn and cheese on a delicious pizza base."),
            ("Indi Tandoori Paneer Pizza", "Pizza", "Veg", 299, "Tandoori-style paneer with Indian spices."),
            ("Indi Tandoori Chicken Pizza", "Pizza", "Non-Veg", 329, "Tandoori chicken with Indian-style flavours."),
            ("Chicken Dominator Pizza", "Pizza", "Non-Veg", 399, "Pizza loaded with different chicken toppings."),
            ("Pepper Barbecue Chicken Pizza", "Pizza", "Non-Veg", 249, "Chicken with smoky barbecue flavour."),
            ("Chicken Sausage Pizza", "Pizza", "Non-Veg", 199, "Pizza topped with chicken sausage."),
            ("Chicken Golden Delight Pizza", "Pizza", "Non-Veg", 299, "Chicken sausage and barbecue chicken toppings."),
            ("Non Veg Supreme Pizza", "Pizza", "Non-Veg", 349, "Pizza with assorted chicken toppings."),
            ("Garlic Breadsticks", "Snacks", "Veg", 99, "Baked breadsticks flavoured with garlic."),
            ("Stuffed Garlic Bread", "Snacks", "Veg", 149, "Garlic bread stuffed with cheese and vegetables."),
            ("Cheesy Dip", "Snacks", "Veg", 30, "Creamy cheese dip for pizza and bread."),
            ("Taco Mexicana Veg", "Snacks", "Veg", 99, "Crispy taco filled with seasoned vegetables."),
            ("Taco Mexicana Non Veg", "Snacks", "Non-Veg", 119, "Crispy taco filled with spicy chicken."),
            ("Veg Parcel", "Snacks", "Veg", 49, "Baked parcel filled with seasoned vegetables."),
            ("Chicken Parcel", "Snacks", "Non-Veg", 69, "Baked parcel with a savoury chicken filling."),
            ("Paneer Tikka Stuffed Garlic Bread", "Snacks", "Veg", 179, "Garlic bread stuffed with paneer tikka."),
            ("Choco Lava Cake", "Desserts", "Veg", 109, "Warm chocolate cake with a molten centre."),
            ("Butterscotch Mousse Cake", "Desserts", "Veg", 109, "Soft cake with creamy butterscotch flavour."),
            ("Brownie Fantasy", "Desserts", "Veg", 119, "Chocolate brownie dessert."),
            ("Classic Cold Coffee", "Beverages", "Veg", 99, "Chilled coffee blended with milk."),
            ("Pepsi", "Beverages", "Veg", 60, "Chilled carbonated soft drink."),
            ("7Up", "Beverages", "Veg", 60, "Refreshing lemon-lime soft drink."),
            ("Mirinda", "Beverages", "Veg", 60, "Orange-flavoured refreshing soft drink."),
        ]

        added = 0

        for name, category, food_type, price, description in foods:
            food, created = FoodItem.objects.get_or_create(
                restaurant=restaurant,
                name=name,
                defaults={
                    "category": category,
                    "food_type": food_type,
                    "price": price,
                    "description": description,
                }
            )

            if created:
                added += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully added {added} items to Domino's Pizza!"
            )
        )