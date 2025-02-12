from django.shortcuts import render
import requests
from django.http import HttpResponse
from anaid.utils import scrape_data, get_appid, get_app_name, get_cat, webapp_scrape_handler
from anaid.models import APP, Category, Data
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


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
                    webapp_scrape_handler(app_id, app_name, category, scraped_data)
    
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


@csrf_exempt  # Disable CSRF for this view (use with caution in production)
def web_scrape_handler(request):
    if request.method == "POST":
        try:
            # Parse the JSON data sent by the Chrome extension
            data = json.loads(request.body)
            app_id = data.get("app_id")
            app_name = data.get("app_name")
            app_category = data.get("app_category")
            app_data = data.get("app_data")

            # Save the data to the database
            if app_category:
                category_obj, created = Category.objects.get_or_create(name=app_category)
                app = APP.objects.create(APP_id=app_id, name=app_name, category=category_obj)
                for data_item in app_data:
                    data_obj, created = Data.objects.get_or_create(name=data_item)
                    app.data.add(data_obj)

            return JsonResponse({"status": "success", "message": "Data saved successfully"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=500)
    return JsonResponse({"status": "error", "message": "Invalid request method"}, status=400)