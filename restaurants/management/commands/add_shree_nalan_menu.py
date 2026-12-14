from django.core.management.base import BaseCommand
from restaurants.models import Restaurant, FoodItem


class Command(BaseCommand):
    help = "Add Shree Nalan Kitchen menu"

    def handle(self, *args, **kwargs):

        restaurant = Restaurant.objects.get(name="Shree Nalan Kitchen")

        foods = [
            ("Chicken Biryani", "Biriyani", "Non-Veg", 180, "Aromatic rice cooked with tender chicken and spices."),
            ("Mutton Biryani", "Biriyani", "Non-Veg", 260, "Rich biryani prepared with flavourful mutton."),
            ("Egg Biryani", "Biriyani", "Non-Veg", 140, "Spiced rice served with boiled eggs."),
            ("Veg Biryani", "Biriyani", "Veg", 140, "Fragrant rice cooked with fresh vegetables."),
            ("Paneer Biryani", "Biriyani", "Veg", 170, "Biryani prepared with soft paneer."),
            ("Chicken Fried Rice", "Fried Rice", "Non-Veg", 160, "Fried rice tossed with chicken and vegetables."),
            ("Egg Fried Rice", "Fried Rice", "Non-Veg", 130, "Stir-fried rice with egg and vegetables."),
            ("Veg Fried Rice", "Fried Rice", "Veg", 120, "Rice tossed with fresh vegetables."),
            ("Schezwan Chicken Fried Rice", "Fried Rice", "Non-Veg", 180, "Spicy Schezwan fried rice with chicken."),
            ("Schezwan Veg Fried Rice", "Fried Rice", "Veg", 140, "Spicy fried rice with mixed vegetables."),
            ("Chicken Noodles", "Fast Food", "Non-Veg", 160, "Noodles tossed with chicken and vegetables."),
            ("Egg Noodles", "Fast Food", "Non-Veg", 130, "Noodles prepared with scrambled egg."),
            ("Veg Noodles", "Fast Food", "Veg", 120, "Stir-fried noodles with vegetables."),
            ("Schezwan Chicken Noodles", "Fast Food", "Non-Veg", 180, "Hot Schezwan noodles with chicken."),
            ("Gobi Manchurian", "Snacks", "Veg", 130, "Crispy cauliflower tossed in Manchurian sauce."),
            ("Paneer 65", "Snacks", "Veg", 160, "Spicy fried paneer starter."),
            ("Chicken 65", "Snacks", "Non-Veg", 170, "Crispy chicken pieces with South Indian spices."),
            ("Chicken Lollipop", "Snacks", "Non-Veg", 190, "Crispy chicken lollipops with spicy seasoning."),
            ("Chilli Chicken", "Snacks", "Non-Veg", 180, "Chicken tossed with chilli and sauces."),
            ("Pepper Chicken", "Snacks", "Non-Veg", 190, "Chicken cooked with freshly ground pepper."),
            ("Chicken Manchurian", "Snacks", "Non-Veg", 180, "Chicken pieces coated in Manchurian sauce."),
            ("Tandoori Chicken", "Main Course", "Non-Veg", 280, "Chicken marinated with spices and grilled."),
            ("Butter Chicken", "Main Course", "Non-Veg", 240, "Chicken cooked in creamy tomato gravy."),
            ("Chicken Curry", "Main Course", "Non-Veg", 180, "Traditional chicken curry with Indian spices."),
            ("Paneer Butter Masala", "Main Course", "Veg", 180, "Paneer cooked in creamy tomato gravy."),
            ("Dal Fry", "Main Course", "Veg", 130, "Yellow lentils tempered with Indian spices."),
            ("Butter Naan", "Main Course", "Veg", 50, "Soft naan brushed with butter."),
            ("Garlic Naan", "Main Course", "Veg", 60, "Naan flavoured with fresh garlic."),
            ("Fresh Lime Juice", "Beverages", "Veg", 50, "Refreshing lime juice."),
            ("Badam Milk", "Beverages", "Veg", 70, "Milk flavoured with almonds."),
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
                f"Successfully added {added} items to Shree Nalan Kitchen!"
            )
        )