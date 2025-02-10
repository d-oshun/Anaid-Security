#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from django.core.management.base import BaseCommand

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'anaidtest.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)

class Command(BaseCommand):
    help = 'Calculate risk scores for apps'

    def handle(self, *args, **kwargs):
        # Move the imports here, inside the handle method
        from anaid.models import APP, Data, Category
        from anaid.utils import calculate_risk_scores

        apps = calculate_risk_scores()
        for app in apps:
            self.stdout.write(f"App: {app['name']}, Risk Score: {app['risk_score']}")

class Command(BaseCommand):
    help = 'Calculate risk avg for catergory'
    def handle(self, *args, **kwargs):
        from anaid.models import APP, Data, Category
        from anaid.utils import get_avg_risk
        cat = get_avg_risk("Social Media")
        self.stdout.write(f"Category: {cat['name']}, Risk Score: {cat['risk_score']}")

if __name__ == '__main__':
    main()
