import re
from pathlib import Path
from django.core.management.base import BaseCommand
from django.conf import settings
from restaurants.models import Restaurant, FoodItem


class Command(BaseCommand):
    help = "Bulk upload food images"

    def handle(self, *args, **kwargs):

        base_folder = Path(settings.MEDIA_ROOT) / "food_images"
        updated = 0

        def normalize(name):
            return re.sub(r'[^a-z0-9]', '', name.lower())

        for restaurant in Restaurant.objects.all():

            folder_name = restaurant.name.replace(
                " ", "_"
            ).replace("'", "")

            image_folder = base_folder / folder_name

            if not image_folder.exists():
                continue

            for food in FoodItem.objects.filter(restaurant=restaurant):

                food_key = normalize(food.name)

                for image_path in image_folder.iterdir():

                    if image_path.suffix.lower() in [
                        ".jpg", ".jpeg", ".png", ".webp"
                    ]:

                        if normalize(image_path.stem) == food_key:

                            with image_path.open("rb") as img:
                                food.image.save(
                                    image_path.name,
                                    img,
                                    save=True
                                )

                            updated += 1
                            break

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully uploaded {updated} food images!"
            )
        )