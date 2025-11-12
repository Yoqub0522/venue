import json
from django.core.management.base import BaseCommand
from apps.addres.models import Region, District, Quarter
# python manage.py import_regions apps/addres/management/commands/regions.json

class Command(BaseCommand):
    help = "Import regions, districts, and quarters from JSON file"

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str, help='Path to regions.json file')

    def handle(self, *args, **options):
        with open(options['file_path'], encoding='utf-8') as f:
            data = json.load(f)

        # Regions
        for region_data in data['regions']:
            Region.objects.update_or_create(
                id=region_data['id'],
                defaults={'name': region_data['name']}
            )

        # Districts
        for district_data in data['districts']:
            District.objects.update_or_create(
                id=district_data['id'],
                defaults={
                    'name': district_data['name'],
                    'region_id': district_data['region_id']
                }
            )

        # Quarters
        for quarter_data in data['quarters']:
            Quarter.objects.update_or_create(
                id=quarter_data['id'],
                defaults={
                    'name': quarter_data['name'],
                    'district_id': quarter_data['district_id']
                }
            )

        self.stdout.write(self.style.SUCCESS("✅ Regions, Districts, and Quarters imported successfully!"))
