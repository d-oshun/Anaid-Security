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

    # Get the app name from the <h1> tag with class 'product-header__title'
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

def scrape_data(URL):
    data = []
    URL = "https://apps.apple.com/us/app/instagram/id389801252/"
    r = requests.get(URL)
    soup = BeautifulSoup(r.content, 'html5lib')
    for row in soup.findAll('span', attrs={'class': 'privacy-type__grid-content privacy-type__data-category-heading'}):
        data.append(row.text)
    return data

import requests
from bs4 import BeautifulSoup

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
    
#     # Return None if category element not found
#     return "Unknown Category"


def web_scrape_handler(app_id, app_name, app_category, app_data):
    if app_category:
        category_obj, created = Category.objects.get_or_create(name=app_category)
        app  = APP.objects.create(APP_id=app_id, name=app_name, category=category_obj)
        for data in app_data:
            data_obj, created = Data.objects.get_or_create(name=data)
            app.data.add(data_obj)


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

def calculate_risk_scores():
    apps = APP.objects.annotate(
    high_count=Count('data', filter=Q(data__sensitivity='high')),
    med_count=Count('data', filter=Q(data__sensitivity='medium')),
    low_count=Count('data', filter=Q(data__sensitivity='low')),

    
    cal_risk_score=F('high_count') * 3 + F('med_count') * 2 + F('low_count') * 1
    )

    for app in apps:
        app.risk_score = app.cal_risk_score
        app.save()
    return apps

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
    category = app.category
    category_risk_score = category.risk_score
    agg_data = APP.objects.filter(category=category).aggregate(
        mean_risk=Avg('risk_score'),
        stddev_risk=StdDev('risk_score')
        )
    mean_risk = agg_data['mean_risk']
    stddev_risk = agg_data['stddev_risk']
    rel_risk_score = (category_risk_score - mean_risk ) / stddev_risk
    stars = round((rel_risk_score + 3) / 6 * 4) + 1  # Scale to 1-5
    # normalized_score = (app.rel_risk_score + 3) / 6 * 100  # Shift and scale percent out of 100
    app.rel_risk_score = stars
    app.save()
    return app 


# get the app
# get the category based on the app.catergory
# get the standard deviation of the app risk score from the category risk score
# save the app relative risk score to the app