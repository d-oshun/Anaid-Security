from django.shortcuts import render
import requests
from anaid.utils import risk_counter, privacy_score, scrape_data
from django.http import JsonResponse , HttpResponse
from bs4 import BeautifulSoup
import json
from .models import App
# Create your views here.

from django.http import HttpResponse
from django.shortcuts import render

def index(request):
     return render(request, 'index.html')

def update_apps(request):
    if request.method == 'POST':
        url = request.POST.get("url")
        scraped_data = scrape_data(url)
        for item in scraped_data:
            obj, created = App.objects.get_or_create(app_id=item)
            if created:
                obj.save()
    return JsonResponse({'status': 'success'})