import requests
from django.http import JsonResponse , HttpResponse
from bs4 import BeautifulSoup
import json
from .models import *
from django.db.models import Q, Count, F, Sum, Avg, StdDev
import numpy as np

def get_appid(url):
    r = requests.get(url)
    soup = BeautifulSoup(r.content, 'html5lib')
    tag = soup.find('meta', attrs={'name' : 'apple:content_id'})
    if tag and 'content' in tag.attrs:
        app_id = tag['content']
        return app_id
    else:
        return None

def get_app_name(url):
    r = requests.get(url)
    soup = BeautifulSoup(r.content, 'html5lib')

    app_name_tag = soup.find('h1', class_='product-header__title')
    if app_name_tag:

        age_rating = app_name_tag.find('span', class_='badge')
        if age_rating:
            age_rating.decompose()

        app_name = app_name_tag.text.strip()
        return app_name
    else:
        return None



def scrape_data(URL):
    data = []
    r = requests.get(URL)
    soup = BeautifulSoup(r.content, 'html5lib')
    for row in soup.findAll('span', attrs={'class': 'privacy-type__grid-content privacy-type__data-category-heading'}):
        if row.text not in data:
            data.append(row.text)
    print(data)
    return data

def get_cat(URL):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
    }
    
    r = requests.get(URL, headers=headers)  # Mimic a real browser request
    soup = BeautifulSoup(r.content, 'html.parser')

    # Find all 'div' elements within the information list
    info_items = soup.find_all('div', class_='information-list__item')

    for item in info_items:
        dt_tag = item.find('dt', class_='information-list__item__term')
        
        # Check if the 'dt' contains the word 'Category'
        if dt_tag and dt_tag.text.strip() == "Category":
            dd_tag = item.find('dd', class_='information-list__item__definition')
            if dd_tag:
                genre_tag = dd_tag.find('a', class_='link')
                if genre_tag:
                    return genre_tag.text.strip()  # Extract category name
    
    return "Unknown Category"


def webapp_scrape_handler(app_id, app_name, app_category, app_data):
    app_name = app_name.strip()
    if app_category:
        category_obj, created = Category.objects.get_or_create(name=app_category)

        app = APP.objects.filter(APP_id=app_id).first()

        if not app:
            app = APP.objects.create(APP_id=app_id, name=app_name, category=category_obj)
    
            for data_name in app_data:
                try:
                    data_obj = Data.objects.get(name=data_name)
                    app.data.add(data_obj)
                    

                except Data.DoesNotExist:
                    print(f"Data with name '{data_name}' does not exist.")
        else:
            print(f"App '{app_name}' already exists. Skipping data addition.")

        calculate_risk_scores(app)
        calculate_category_risk(app_category)
        print(f"Risk score for {app_name}: {app.risk_score}")
        calculate_rel_risk(app_name)
        response_data = {
            'app_id': app.id,
            'app_name': app.name,
            'risk_score': app.risk_score,
            'rel_risk_score': app.rel_risk_score,
            'data_collected': list(app.data.values_list('name', flat=True))
        }
        
        return JsonResponse(response_data)




def calculate_risk_scores(app):
    print(f"Calculating risk scores for {app.name}")

    app_data_counts = app.data.aggregate(
        high_count=Count('id', filter=Q(sensitivity='high')),
        med_count=Count('id', filter=Q(sensitivity='medium')),
        low_count=Count('id', filter=Q(sensitivity='low'))
    )
    print(f"Data:", app.data)
    
    # Calculate the risk score (weights: high=3, medium=2, low=1)
    high_count = app_data_counts.get('high_count', 0)
    med_count = app_data_counts.get('med_count', 0)
    low_count = app_data_counts.get('low_count', 0)

    print(f"High Count: {high_count}, Med Count: {med_count}, Low Count: {low_count}")

    risk_score = (high_count * 3) + (med_count * 2) + (low_count * 1)
    print(f"Risk Score for {app.name}: {risk_score}")
    app.risk_score = risk_score
    app.save()  # Save the calculated risk score to the app 
    return risk_score


def calculate_category_risk(category_name):
    category = Category.objects.get(name=category_name)
    apps = APP.objects.filter(category__name=category_name)
    
    high_count=Count('data', filter=Q(data__sensitivity='high')),
    med_count=Count('data', filter=Q(data__sensitivity='medium')),
    low_count=Count('data', filter=Q(data__sensitivity='low')),

    risk_score=F('high_count') * 3 + F('med_count') * 2 + F('low_count') * 1
    risk_scores = list(apps.values_list('risk_score', flat=True))
    risk_mean = np.mean(risk_scores) if risk_scores else 0
    for cat in Category.objects.filter(name=category_name):
        cat.risk_score = risk_mean
        cat.save()
    return category
    

def calculate_rel_risk(app_name):
    app = APP.objects.get(name=app_name)
    # Get all apps in the same category as this app
    apps_in_category = APP.objects.filter(category=app.category)
    
    # Aggregate the mean and standard deviation for the risk scores
    agg = apps_in_category.aggregate(
        mean=Avg('risk_score'),
        stddev=StdDev('risk_score')
    )
    
    individual_risk = app.risk_score
    
    # Calculate z-score; if stddev is zero (or None), set z to 0
    if not agg['stddev'] or agg['stddev'] == 0:
        z = 0
    else:
        z = (individual_risk - agg['mean']) / agg['stddev']
    
    # Normalize to a 0-100 scale
    normalized = (z + 3) / 6 * 100  # +3 shifts -3σ to +3σ → 0-6 scale
    normalized = max(0, min(100, normalized))
    normalized = round(normalized, 2)
    
    app.rel_risk_score = normalized
    app.save()
    return normalized

# def calculate_rel_risk(app_name):
#     app = APP.objects.get(name=app_name)
#     category = app.category
#     category_risk_score = category.risk_score
#     agg_data = APP.objects.filter(category=category).aggregate(
#         mean_risk=Avg('risk_score'),
#         stddev_risk=StdDev('risk_score')
#         )
#     mean_risk = agg_data['mean_risk']
#     stddev_risk = agg_data['stddev_risk']
#     if stddev_risk == 0:
#         rel_risk_score = mean_risk
#     else:
#         rel_risk_score = (category_risk_score - mean_risk ) / stddev_risk
#     #stars = round((rel_risk_score + 3) / 6 * 4) + 1  # Scale to 1-5
#     normalized_score = (rel_risk_score + 3) / 6 * 100  # Shift and scale percent out of 100
#     normalized_score = max(0, min(100, normalized_score))
#     app.rel_risk_score = normalized_score
#     app.save()
#     return normalized_score 


# get the app
# get the category based on the app.catergory
# get the standard deviation of the app risk score from the category risk score
# save the app relative risk score to the app


def update_all_apps_rel_risk():
    for category in Category.objects.all():
        apps = APP.objects.filter(category=category)
        if not apps.exists():
            continue
        
        agg = apps.aggregate(
            mean=Avg('risk_score'),
            stddev=StdDev('risk_score')
        )
        
        for app in apps:
            # Use APP'S OWN RISK SCORE (not category's)
            individual_risk = app.risk_score
            
            if agg['stddev'] == 0:
                z = 0
            else:
                z = (individual_risk - agg['mean']) / agg['stddev']
            
            # Normalize to 0-100 scale
            normalized = (z + 3) / 6 * 100  # +3 shifts -3σ to +3σ → 0-6
            normalized = max(0, min(100, normalized))
            normalized = round(normalized, 2)
            app.rel_risk_score = normalized
            
        
        APP.objects.bulk_update(apps, ['rel_risk_score'])