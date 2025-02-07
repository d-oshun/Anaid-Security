from django.shortcuts import render
import requests
from django.http import HttpResponse
from anaid.utils import scrape_data, get_appid, get_app_name, get_cat, web_scrape_handler
from anaid.models import APP, Category, Data
def index(request):
     scraped_data = None
     category = None

     if request.method == 'POST':
          url = request.POST.get('url')
          if url:
               app_id = get_appid(url)
            
               # Check if app exists first
               existing_app = APP.objects.filter(APP_id=app_id).first()
               if not existing_app:
                    category = get_cat(url)
                    app_name = get_app_name(url)
                    scraped_data = scrape_data(url)
                    web_scrape_handler(app_id, app_name, category, scraped_data)
    
     #           scraped_data = get_appid(url)
     #      if app_id:
     #           app = APP.objects.get(APP_id=app_id).first()
     #      if app:
     #           scraped_data = app.data.all()
     #      else:
     #           app_name = get_app_name(url)
     #           app_id = get_appid(url)
     #           data = scrape_data(url)
     #           new_app = APP.objects.create(APP_id=app_id, name=app_name)
     #           new_app.save()
     return render(request, 'index.html', {"scraped_data": scraped_data, "category": category} )

