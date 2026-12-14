from django.core.management.base import BaseCommand
from restaurants.models import Restaurant, FoodItem


class Command(BaseCommand):
    help = "Add KFC menu"

    def handle(self, *args, **kwargs):

        restaurant = Restaurant.objects.get(name="KFC")

        foods = [
            ("Hot & Crispy Chicken", "Snacks", "Non-Veg", 199, "Crispy fried chicken with a spicy coating."),
            ("Chicken Strips", "Snacks", "Non-Veg", 149, "Tender chicken strips with a crunchy coating."),
            ("Chicken Popcorn", "Snacks", "Non-Veg", 129, "Bite-sized crispy chicken pieces."),
            ("Chicken Wings", "Snacks", "Non-Veg", 169, "Juicy chicken wings with a spicy flavour."),
            ("Boneless Chicken", "Snacks", "Non-Veg", 179, "Tender boneless chicken with a crispy crust."),
            ("Zinger Burger", "Burger", "Non-Veg", 199, "Crispy chicken fillet burger with fresh lettuce."),
            ("Classic Chicken Burger", "Burger", "Non-Veg", 149, "Chicken patty served in a soft burger bun."),
            ("Double Zinger Burger", "Burger", "Non-Veg", 279, "Double chicken fillets with creamy sauce."),
            ("Veg Zinger Burger", "Burger", "Veg", 179, "Crispy vegetarian patty with fresh lettuce."),
            ("Paneer Burger", "Burger", "Veg", 169, "Spiced paneer patty in a soft bun."),
            ("Chicken Twister", "Sandwich", "Non-Veg", 179, "Chicken strips wrapped with fresh vegetables."),
            ("Veg Twister", "Sandwich", "Veg", 149, "Vegetable filling wrapped in a soft tortilla."),
            ("Chicken Rice Bowl", "Rice", "Non-Veg", 199, "Rice served with crispy chicken and sauce."),
            ("Veg Rice Bowl", "Rice", "Veg", 169, "Rice bowl with vegetables and flavourful sauce."),
            ("Chicken Biryani", "Biriyani", "Non-Veg", 199, "Spiced rice served with chicken."),
            ("Chicken Popcorn Bucket", "Snacks", "Non-Veg", 249, "A bucket of crispy chicken popcorn."),
            ("Peri Peri Chicken", "Snacks", "Non-Veg", 219, "Chicken coated with spicy peri peri seasoning."),
            ("Smoky Grilled Chicken", "Snacks", "Non-Veg", 249, "Grilled chicken with smoky seasoning."),
            ("Chicken Nuggets", "Snacks", "Non-Veg", 149, "Crispy bite-sized chicken nuggets."),
            ("Chicken Roll", "Sandwich", "Non-Veg", 169, "Chicken filling wrapped in soft flatbread."),
            ("Veg Roll", "Sandwich", "Veg", 139, "Fresh vegetable filling in a soft wrap."),
            ("French Fries", "Snacks", "Veg", 99, "Golden crispy potato fries."),
            ("Peri Peri Fries", "Snacks", "Veg", 119, "French fries tossed with peri peri seasoning."),
            ("Coleslaw", "Snacks", "Veg", 79, "Creamy cabbage and carrot salad."),
            ("Chicken Popcorn Rice Bowl", "Rice", "Non-Veg", 189, "Rice topped with crispy chicken popcorn."),
            ("Chocolate Brownie", "Desserts", "Veg", 99, "Rich chocolate brownie dessert."),
            ("Chocolate Lava Cake", "Desserts", "Veg", 109, "Chocolate cake with a soft molten centre."),
            ("Pepsi", "Beverages", "Veg", 60, "Chilled carbonated soft drink."),
            ("7Up", "Beverages", "Veg", 60, "Refreshing lemon-lime drink."),
            ("Mango Drink", "Beverages", "Veg", 70, "Sweet and refreshing mango-flavoured drink."),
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
                f"Successfully added {added} items to KFC!"
            )
        )