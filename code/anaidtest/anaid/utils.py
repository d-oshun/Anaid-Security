import requests
from django.http import JsonResponse , HttpResponse
from bs4 import BeautifulSoup
import json
nonspecial_personal_data = ["name", "address", "phone number", "email", "purchases",  "Contact Info", "Identifiers", "Purchases", "Contacts", "User Content", "Search History", "Browsing History", "Identifiers"]

sensitive_personal_data = ["location","credit card number", "bank account number", "passport number", "driver's license number", ]

def scrape_data():
    data = []
    URL = "https://apps.apple.com/us/app/instagram/id389801252/"
    r = requests.get(URL)
    soup = BeautifulSoup(r.content, 'html5lib')
    tag = soup.find('meta', attrs={'name' : 'apple:content_id'})
    if tag and 'content' in tag.attrs:
        app_id = tag['content']
        data.append(app_id)
    # for row in soup.findAll('span', attrs={'class': 'privacy-type__grid-content privacy-type__data-category-heading'}):
    #     data.append(row.text)
    return data

def risk_counter(data):
    risk_score = 0
    for i in data:
        if i in nonspecial_personal_data:
            risk_score += 1
        elif i in sensitive_personal_data:
            risk_score += 2
    return risk_score
    
def privacy_score(data):
    r1 = 0
    r2 = 0
    for i in data:
        if i in nonspecial_personal_data:
            r1 += 1
        elif i in sensitive_personal_data:
            r2 += 1
    return (r1, r2)
    