from django.core.management.base import BaseCommand
from anaid.models import APP
from anaid.utils import calculate_category_risk

class Command(BaseCommand):
    help = 'Calculate risk avg for catergory'
    def handle(self, *args, **kwargs):

        cat = calculate_category_risk("Social Media")
        self.stdout.write(f"Category: {cat.name}, Risk Score: {cat.risk_score}")
