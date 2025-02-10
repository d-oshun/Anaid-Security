from django.core.management.base import BaseCommand
from anaid.models import APP
from anaid.utils import calculate_risk_scores
class Command(BaseCommand):
    help = 'Calculate risk scores for apps'

    def handle(self, *args, **kwargs):

        apps = calculate_risk_scores()
        for app in apps:
            self.stdout.write(f"App: {app.name}, Risk Score: {app.risk_score}")
