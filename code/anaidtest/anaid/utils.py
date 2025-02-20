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

# def get_app_name(url):
#     r = requests.get(url)
#     soup = BeautifulSoup(r.content, 'html5lib')
#     tag = soup.find('meta', attrs={'name' : 'apple:content_id'})
#     if tag and 'content' in tag.attrs:
#         app_name = tag['content']
#         return app_name
#     else:
#         return None

# def scrape_data(URL):
#     unique_data = set()  
#     r = requests.get(URL)
#     soup = BeautifulSoup(r.content, 'html5lib')
    
#     privacy_cards = soup.find('div', class_='app-privacy__cards')
    
#     if not privacy_cards:
#         print("❌ Privacy data not found on the page!")
#         return []

#     for card in privacy_cards.find_all('div', class_='app-privacy__card'):
#         heading = card.find('h3', class_='privacy-type__heading')
#         if heading:
#             items = card.find_all('span', class_='privacy-type__grid-content')
#             for item in items:
#                 if 'privacy-type__data-category-heading' not in item.get('class', []):
#                     data_name = item.text.strip()
#                     unique_data.add(data_name)

#     print(f"✅ Scraped data: {list(unique_data)}")  # Debugging output
#     return list(unique_data)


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

# def get_cat(URL):
#     r = requests.get(URL)
#     soup = BeautifulSoup(r.content, 'html5lib')
    
#     # Look for the category/genre element in the app store page
#     genre_tag = soup.find('dd', class_='information-list__item__definition').find('a', class_='link')
    
#     # Extract and return the category name if found
#     if genre_tag:
#         genre = genre_tag.text.strip()
#         return genre      
    


# def webapp_scrape_handler(app_id, app_name, app_category, app_data):
#     if app_category:
#         category_obj, created = Category.objects.get_or_create(name=app_category)
#         app = APP.objects.create(APP_id=app_id, name=app_name, category=category_obj)

#         # Ensure app_data is a list
#         if isinstance(app_data, list):  
#             for data in app_data:
#                 # Fetch the existing Data object with the correct sensitivity
#                 data_obj, created = Data.objects.get_or_create(name=data)
#                 app.data.add(data_obj)  # Link the existing Data object to the app

#         calculate_risk_scores(app_id)
#         calculate_category_risk(app_category)
#         calculate_rel_risk(app_name)
#         #get_des(app_category, app_name, app_data, app_risk, cat_risk, rel_risk)


# #def get_des(app_category, app_name, app_data, app_risk, cat_risk, rel_risk):
#     #comunicates with an ai api, i will give it info about the app and a prompt to explain w
#     #why the app has this risk score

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
                    print(f"Data to be associated: {app_data}")
                    print(f"Current app data: {list(app.data.all())}")
                except Data.DoesNotExist:
                    print(f"Data with name '{data_name}' does not exist.")
        else:
            print(f"App '{app_name}' already exists. Skipping data addition.")

        calculate_risk_scores(app)
        calculate_category_risk(app_category)

        calculate_rel_risk(app_name)
        response_data = {
            'app_id': app.id,
            'app_name': app.name,
            'risk_score': app.risk_score,
            'rel_risk_score': app.rel_risk_score,
            'data_collected': list(app.data.values_list('name', flat=True))
        }
        
        return JsonResponse(response_data)


# orm :
# SELECT 
#     app.id,
#     app.name,
#     COUNT(CASE WHEN data.sensitivity = 'high' THEN 1 ELSE NULL END) AS high_count,
#     COUNT(CASE WHEN data.sensitivity = 'medium' THEN 1 ELSE NULL END) AS medium_count,
#     COUNT(CASE WHEN data.sensitivity = 'low' THEN 1 ELSE NULL END) AS low_count
# FROM 
#     app
# LEFT JOIN 
#     app_data ON app.id = app_data.app_id
# LEFT JOIN 
#     data ON app_data.data_id = data.id
# GROUP BY 
#     app.id, app.name;

def calculate_risk_scores(app):
    app_data_counts = app.data.aggregate(
        high_count=Count('id', filter=Q(sensitivity='high')),
        med_count=Count('id', filter=Q(sensitivity='medium')),
        low_count=Count('id', filter=Q(sensitivity='low'))
    )
    
    # Calculate the risk score (weights: high=3, medium=2, low=1)
    high_count = app_data_counts.get('high_count', 0)
    med_count = app_data_counts.get('med_count', 0)
    low_count = app_data_counts.get('low_count', 0)

    risk_score = high_count * 3 + med_count * 2 + low_count * 1
    app.risk_score = risk_score
    app.save()  # Save the calculated risk score to the app
    
    return risk_score


    # apps = app.objects.aggregate(
    # high_count=Count('data', filter=Q(data__sensitivity='high')),
    # med_count=Count('data', filter=Q(data__sensitivity='medium')),
    # low_count=Count('data', filter=Q(data__sensitivity='low')),

    
    # cal_risk_score=F('high_count') * 3 + F('med_count') * 2 + F('low_count') * 1
    # )

    # for app in apps:
    #     app.risk_score = app.cal_risk_score
    #     app.save()
    # return apps

# def get_risk_avg():
#     apps = APP.objects()
#     high_count = apps.aggregate(avg_high=Avg('high_count'))
#     med_count = apps.aggregate(avg_med=Avg('med_count'))
#     low_count = apps.aggregate(avg_low=Avg('low_count'))

#     high_mean, high_std = np.mean(high_count), np.std(high_count)
#     med_mean, med_std = np.mean(med_count), np.std(med_count)
#     low_mean, low_std = np.mean(low_count), np.std(low_count)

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