from django.core.management.base import BaseCommand
from anaid.models import APP
from anaid.utils import calculate_rel_risk

class Command(BaseCommand):
    help = 'Calculate risk scores for apps in relation to the average risk score of that category'

    def handle(self, *args, **kwargs):

        app = calculate_rel_risk("Instagram")
        self.stdout.write(f"App: {app.name}, Risk Score: {app.rel_risk_score} stars")
