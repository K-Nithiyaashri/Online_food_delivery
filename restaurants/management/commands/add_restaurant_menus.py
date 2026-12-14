from django.core.management.base import BaseCommand
from restaurants.models import Restaurant, FoodItem


class Command(BaseCommand):
    help = "Add Nithya Amirtham food menu"

    def handle(self, *args, **kwargs):

        restaurant = Restaurant.objects.get(name="Nithya Amirtham")

        foods = [
            ("Idly", "Tiffin", "Veg", 40, "Soft steamed South Indian rice cakes."),
            ("Guntur Podi Idli", "Tiffin", "Veg", 70, "Idli tossed with spicy podi."),
            ("Masala Dosa", "Tiffin", "Veg", 90, "Crispy dosa filled with potato masala."),
            ("Plain Uttapam", "Tiffin", "Veg", 70, "Soft and thick South Indian pancake."),
            ("Onion Uttapam", "Tiffin", "Veg", 90, "Uttapam topped with fresh onions."),
            ("Appam", "Tiffin", "Veg", 50, "Soft rice pancake with crispy edges."),
            ("Poori", "Tiffin", "Veg", 60, "Fluffy deep-fried wheat bread."),
            ("Pongal", "Tiffin", "Veg", 60, "Rice and lentil dish with mild spices."),
            ("South Indian Meals", "Meals", "Veg", 180, "Traditional South Indian vegetarian meal."),
            ("Nithyam Special Meals", "Meals", "Veg", 250, "Special vegetarian meal with assorted dishes."),
            ("Lunch Combo", "Meals", "Veg", 150, "A convenient vegetarian lunch combination."),
            ("Curd Rice", "Rice", "Veg", 80, "Rice mixed with fresh curd."),
            ("Sambar Rice", "Rice", "Veg", 80, "Rice cooked with flavourful sambar."),
            ("Rasam Rice", "Rice", "Veg", 80, "Rice served with peppery rasam."),
            ("Variety Rice", "Rice", "Veg", 90, "Traditional South Indian flavoured rice."),
            ("Veg Fried Rice", "Fried Rice", "Veg", 130, "Rice stir-fried with mixed vegetables."),
            ("Mushroom Fried Rice", "Fried Rice", "Veg", 150, "Fried rice prepared with mushrooms."),
            ("Paneer Fried Rice", "Fried Rice", "Veg", 160, "Fried rice tossed with paneer."),
            ("Veg Biryani", "Biriyani", "Veg", 140, "Aromatic basmati rice with vegetables."),
            ("Mushroom Biryani", "Biriyani", "Veg", 160, "Flavourful biryani cooked with mushrooms."),
            ("Paneer Biryani", "Biriyani", "Veg", 170, "Basmati biryani with paneer pieces."),
            ("Paneer Butter Masala", "Main Course", "Veg", 180, "Paneer cooked in creamy tomato gravy."),
            ("Kadai Paneer", "Main Course", "Veg", 190, "Paneer cooked with capsicum and spices."),
            ("Dal Tadka", "Main Course", "Veg", 130, "Yellow lentils tempered with Indian spices."),
            ("Butter Naan", "Indian Breads", "Veg", 50, "Soft Indian bread brushed with butter."),
            ("Garlic Naan", "Indian Breads", "Veg", 60, "Naan topped with aromatic garlic."),
            ("Gobi 65", "Starters", "Veg", 120, "Crispy cauliflower tossed with spices."),
            ("Paneer 65", "Starters", "Veg", 160, "Spicy fried paneer starter."),
            ("Gulab Jamun", "Sweets", "Veg", 50, "Soft milk dumplings in sugar syrup."),
            ("Filter Coffee", "Beverages", "Veg", 40, "Traditional South Indian filter coffee."),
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
                f"Successfully added {added} food items to Nithya Amirtham!"
            )
        )