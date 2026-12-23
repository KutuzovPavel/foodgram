import json

from django.conf import settings
from django.core.management.base import BaseCommand
from recipes.models import Ingredient


class Command(BaseCommand):
    help = 'Load ingredients from JSON file'

    def handle(self, *args, **options):
        file_path = settings.BASE_DIR.parent / 'data' / 'ingredients.json'
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            Ingredient.objects.bulk_create(
                (Ingredient(**item) for item in data),
                ignore_conflicts=True
            )
            self.stdout.write(self.style.SUCCESS('Ingredients loaded!'))
