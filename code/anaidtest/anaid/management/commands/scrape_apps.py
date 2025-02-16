import requests
from bs4 import BeautifulSoup
from django.core.management.base import BaseCommand
from anaid.models import APP, Category, Data
from anaid.utils import get_appid, get_app_name, get_cat, scrape_data, webapp_scrape_handler

class Command(BaseCommand):
    help = "Scrape apps from a specific iOS App Store category"

    def add_arguments(self, parser):
        parser.add_argument(
            'category_url',
            type=str,
            help='The URL of the iOS App Store category to scrape'
        )

    def handle(self, *args, **kwargs):
        category_url = kwargs['category_url']
        self.stdout.write(f"Starting to scrape apps from: {category_url}")

        # Scrape the category page for app URLs
        app_urls = self.scrape_category_page(category_url)

        # Process each app URL
        for app_url in app_urls:
            self.process_app(app_url)

        self.stdout.write(self.style.SUCCESS("Finished scraping apps!"))

    def scrape_category_page(self, category_url):
        """Scrape the category page to get all app URLs."""
        headers = {
            "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                           "AppleWebKit/537.36 (KHTML, like Gecko) "
                           "Chrome/114.0.0.0 Safari/537.36")
        }
        response = requests.get(category_url, headers=headers)
        soup = BeautifulSoup(response.content, 'html.parser')

        # Use a more general selector since the href is a full URL
        app_links = soup.select('a.we-lockup.targeted-link')
        app_urls = set()
        base_url = "https://apps.apple.com"

        for link in app_links:
            href = link.get('href')
            if not href:
                continue
            # If href is already a full URL, use it; otherwise, prepend the base URL
            if href.startswith("http"):
                full_url = href
            else:
                full_url = f"{base_url}{href}"
            # Remove query parameters for consistency
            app_urls.add(full_url.split('?')[0])

        self.stdout.write(f"Found {len(app_urls)} apps in this category.")
        return list(app_urls)

    def process_app(self, app_url):
        """Process a single app URL."""
        self.stdout.write(f"Processing app: {app_url}")

        # Check if the app already exists in the database
        app_id = get_appid(app_url)
        if APP.objects.filter(APP_id=app_id).exists():
            self.stdout.write(f"App {app_id} already exists. Skipping...")
            return

        # Scrape app details
        app_name = get_app_name(app_url)
        app_category = get_cat(app_url)
        app_data = scrape_data(app_url)

        if not app_name or not app_category:
            self.stdout.write(self.style.ERROR(f"Failed to scrape app: {app_url}"))
            return

        # Save the app to the database
        try:
            webapp_scrape_handler(app_id, app_name, app_category, app_data)
            self.stdout.write(self.style.SUCCESS(f"Successfully saved app: {app_name}"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error saving app {app_name}: {str(e)}"))
