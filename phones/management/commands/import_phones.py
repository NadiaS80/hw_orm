import csv
from django.utils.text import slugify
from datetime import datetime

from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    def add_arguments(self, parser):
        pass


    def handle(self, *args, **options):
        with open('phones.csv', 'r', encoding='utf-8') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone in phones:
            id_in_db = Phone.objects.filter(id=int(phone['id'])).exists()
            if id_in_db:
                continue
            lte_exists = True
            if phone['lte_exists'] == 'False':
                lte_exists = False
            teleport_phone = Phone(
                id=int(phone['id']),
                name=phone['name'],
                image=phone['image'],
                price=int(phone['price']),
                release_date=datetime.strptime(phone['release_date'], '%Y-%m-%d').date(),
                lte_exists=lte_exists,
                slug=slugify(phone['name']),
            )
            teleport_phone.save()