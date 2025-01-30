import requests
from django.http import JsonResponse , HttpResponse
from bs4 import BeautifulSoup
import json
from .models import *
from django.db.models import Q, Count, F, Sum, Avg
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
    tag = soup.find('meta', attrs={'name' : 'apple:content_id'})
    if tag and 'content' in tag.attrs:
        app_name = tag['content']
        return app_name
    else:
        return None

def scrape_data(URL):
    data = []
    URL = "https://apps.apple.com/us/app/instagram/id389801252/"
    r = requests.get(URL)
    soup = BeautifulSoup(r.content, 'html5lib')
    for row in soup.findAll('span', attrs={'class': 'privacy-type__grid-content privacy-type__data-category-heading'}):
        data.append(row.text)
    return data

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
    

def get_rel_risk_score(category):
    apps = APP.objects.filter(category=category)
    for app in apps:
        #standard deviation of individual risk scores from the average
        rel_risk_score = (app.risk_score - risk_mean) / risk_std
        app.rel_risk_score = rel_risk_score