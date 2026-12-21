from django.conf import settings
from django.core.management.base import BaseCommand
from recipes.models import Ingredient
import json


class Command(BaseCommand):
    help = 'Load ingredients from JSON file'

    def handle(self, *args, **options):
        file_path = settings.BASE_DIR.parent / 'data' / 'ingredients.json'
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            ingredients = [
                Ingredient(
                    name=item['name'],
                    measurement_unit=item['measurement_unit']
                ) for item in data
            ]
            Ingredient.objects.bulk_create(ingredients, ignore_conflicts=True)
            self.stdout.write(self.style.SUCCESS('Ingredients loaded!'))
