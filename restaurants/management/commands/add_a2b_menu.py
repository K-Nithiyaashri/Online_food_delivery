from django.core.management.base import BaseCommand
from restaurants.models import Restaurant, FoodItem


class Command(BaseCommand):
    help = "Add A2B menu"

    def handle(self, *args, **kwargs):

        restaurant = Restaurant.objects.get(name="A2B (Adyar Ananda Bhavan)")

        foods = [
            ("Idly", "Tiffin", "Veg", 50, "Soft steamed idlis served with sambar and chutney."),
            ("Medhu Vada", "Snacks", "Veg", 45, "Crispy lentil fritters with a soft centre."),
            ("Ghee Pongal", "Tiffin", "Veg", 90, "Traditional pongal flavoured with ghee and pepper."),
            ("Ven Pongal", "Tiffin", "Veg", 75, "Rice and lentils cooked with mild spices."),
            ("Plain Dosa", "Tiffin", "Veg", 80, "Golden crispy South Indian dosa."),
            ("Ghee Roast", "Tiffin", "Veg", 120, "Crispy dosa roasted with aromatic ghee."),
            ("Masala Dosa", "Tiffin", "Veg", 110, "Dosa filled with seasoned potato masala."),
            ("Mysore Masala Dosa", "Tiffin", "Veg", 130, "Dosa with spicy Mysore chutney and potato filling."),
            ("Rava Dosa", "Tiffin", "Veg", 110, "Crispy semolina dosa with seasoning."),
            ("Onion Uttapam", "Tiffin", "Veg", 110, "Soft uttapam topped with fresh onions."),
            ("Poori Masala", "Tiffin", "Veg", 100, "Fluffy pooris served with potato masala."),
            ("Chola Poori", "Tiffin", "Veg", 120, "Fried bread served with chickpea curry."),
            ("Mini Tiffin", "Tiffin", "Veg", 160, "A combination of popular South Indian breakfast dishes."),
            ("South Indian Meals", "Meals", "Veg", 190, "Traditional vegetarian meal with rice and accompaniments."),
            ("Special Meals", "Meals", "Veg", 240, "Special vegetarian meal with assorted dishes."),
            ("Curd Rice", "Rice", "Veg", 85, "Rice mixed with fresh curd and seasoning."),
            ("Sambar Rice", "Rice", "Veg", 90, "Rice cooked with lentils and vegetables."),
            ("Lemon Rice", "Rice", "Veg", 85, "Rice flavoured with lemon and spices."),
            ("Tomato Rice", "Rice", "Veg", 90, "Rice cooked with tangy tomato masala."),
            ("Veg Fried Rice", "Fried Rice", "Veg", 140, "Stir-fried rice with fresh vegetables."),
            ("Mushroom Fried Rice", "Fried Rice", "Veg", 160, "Fried rice tossed with mushrooms."),
            ("Veg Biryani", "Biriyani", "Veg", 150, "Aromatic basmati rice cooked with vegetables."),
            ("Paneer Biryani", "Biriyani", "Veg", 180, "Flavourful biryani prepared with paneer."),
            ("Paneer Butter Masala", "Main Course", "Veg", 190, "Paneer cooked in creamy tomato gravy."),
            ("Kadai Paneer", "Main Course", "Veg", 200, "Paneer cooked with capsicum and Indian spices."),
            ("Dal Tadka", "Main Course", "Veg", 140, "Yellow lentils tempered with aromatic spices."),
            ("Butter Naan", "Main Course", "Veg", 55, "Soft Indian bread brushed with butter."),
            ("Gobi 65", "Snacks", "Veg", 130, "Crispy cauliflower tossed with spices."),
            ("Gulab Jamun", "Desserts", "Veg", 55, "Soft milk dumplings served in sugar syrup."),
            ("Filter Coffee", "Beverages", "Veg", 45, "Traditional South Indian filter coffee."),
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
                f"Successfully added {added} items to A2B!"
            )
        )