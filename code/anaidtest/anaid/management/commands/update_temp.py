from django.core.management.base import BaseCommand
from anaid.models import Category, APP
from anaid.utils import update_all_apps_rel_risk  # Import your function

class Command(BaseCommand):
    help = 'Calculate relative risk scores for all apps by category'

    def handle(self, *args, **options):
        update_all_apps_rel_risk()  # Execute the function
        self.stdout.write(self.style.SUCCESS('Successfully updated all apps'))