from django.core.management.base import BaseCommand
from restaurants.models import Restaurant, FoodItem


class Command(BaseCommand):
    help = "Add Saravana Bhavan menu"

    def handle(self, *args, **kwargs):

        restaurant = Restaurant.objects.get(name="Saravana Bhavan")

        foods = [
            ("Idly", "Tiffin", "Veg", 50, "Soft steamed idlis served with sambar and chutney."),
            ("Medhu Vada", "Snacks", "Veg", 45, "Crispy outside and soft inside lentil fritters."),
            ("Ghee Pongal", "Tiffin", "Veg", 90, "Traditional pongal flavoured with ghee and pepper."),
            ("Ven Pongal", "Tiffin", "Veg", 70, "Rice and lentils cooked with mild spices."),
            ("Plain Dosa", "Tiffin", "Veg", 70, "Crispy South Indian rice and lentil crepe."),
            ("Ghee Roast", "Tiffin", "Veg", 110, "Golden dosa roasted with ghee."),
            ("Masala Dosa", "Tiffin", "Veg", 100, "Dosa filled with seasoned potato masala."),
            ("Onion Rava Dosa", "Tiffin", "Veg", 110, "Crispy rava dosa topped with onions."),
            ("Mysore Masala Dosa", "Tiffin", "Veg", 120, "Dosa with spicy Mysore chutney and potato filling."),
            ("Rava Idly", "Tiffin", "Veg", 75, "Steamed semolina idlis with aromatic seasoning."),
            ("Poori Masala", "Tiffin", "Veg", 90, "Puffed pooris served with potato masala."),
            ("Chola Poori", "Tiffin", "Veg", 110, "Large fried bread served with chickpea curry."),
            ("Onion Uttapam", "Tiffin", "Veg", 100, "Soft uttapam topped with fresh onions."),
            ("Mini Tiffin", "Tiffin", "Veg", 150, "A combination of selected South Indian breakfast dishes."),
            ("South Indian Meals", "Meals", "Veg", 180, "Traditional vegetarian meal served with accompaniments."),
            ("Special Meals", "Meals", "Veg", 220, "A special selection of vegetarian dishes."),
            ("Curd Rice", "Rice", "Veg", 80, "Rice mixed with fresh curd and seasoning."),
            ("Sambar Rice", "Rice", "Veg", 85, "Rice cooked with lentils and vegetables."),
            ("Lemon Rice", "Rice", "Veg", 80, "Rice flavoured with lemon and spices."),
            ("Tomato Rice", "Rice", "Veg", 85, "Rice cooked with tangy tomato masala."),
            ("Vegetable Biryani", "Biriyani", "Veg", 140, "Aromatic rice cooked with mixed vegetables."),
            ("Paneer Biryani", "Biriyani", "Veg", 170, "Flavourful rice prepared with paneer."),
            ("Veg Fried Rice", "Fried Rice", "Veg", 130, "Rice stir-fried with mixed vegetables."),
            ("Mushroom Fried Rice", "Fried Rice", "Veg", 150, "Fried rice tossed with fresh mushrooms."),
            ("Gobi Manchurian", "Snacks", "Veg", 120, "Crispy cauliflower tossed in savoury sauce."),
            ("Paneer 65", "Snacks", "Veg", 150, "Spicy fried paneer pieces."),
            ("Veg Noodles", "Fast Food", "Veg", 120, "Noodles stir-fried with fresh vegetables."),
            ("Butter Naan", "Main Course", "Veg", 50, "Soft Indian bread brushed with butter."),
            ("Gulab Jamun", "Desserts", "Veg", 50, "Soft milk dumplings served in sugar syrup."),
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
                f"Successfully added {added} items to Saravana Bhavan!"
            )
        )