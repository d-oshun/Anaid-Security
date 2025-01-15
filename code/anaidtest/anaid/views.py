from django.shortcuts import render
import requests
from anaid.utils import risk_counter
from django.http import JsonResponse , HttpResponse
from bs4 import BeautifulSoup
import json
# Create your views here.

from django.http import HttpResponse
from django.shortcuts import render

# def index(request):
#     return render(request, 'index.html')

def index(request):
    data = []
    risk_score = 0
    URL = "https://apps.apple.com/us/app/instagram/id389801252/"
    r = requests.get(URL)
    soup = BeautifulSoup(r.content, 'html5lib')
    data = []
    for row in soup.findAll('span', attrs={'class': 'privacy-type__grid-content privacy-type__data-category-heading'}):
        data.append(row.text)
    risk_score = risk_counter(data)	
    context = {
        'data': data,
        'risk_score': risk_score
    }
    return render(request, 'index.html', context)