from django.shortcuts import render
import requests
from anaid.utils import risk_counter, privacy_score, scrape_data
from django.http import JsonResponse, HttpResponse
from bs4 import BeautifulSoup
import json
from .models import *
from .forms import * 
from django.views.generic import CreateView
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import UserCreationForm
from django.urls import path, include
from django.contrib import messages

# Create your views here.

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

class UserLoginView(LoginView):
    template_name = 'login.html'
    authentication_form = UserLoginForm  # Use the custom login form

    def form_valid(self, form):
        messages.success(self.request, f"Logged in as {self.request.user.name}")
        print(messages.get_messages(self.request))
        return super().form_valid(form), redirect('home') 

class UserSignupView(CreateView):
    model = User
    form_class = UserSignupForm
    template_name = 'signup.html'

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        messages.success(self.request, f"Successfully registered as {user.name}")
        print(messages.get_messages(self.request))
        return redirect("home")

def logout_user(request):
    logout(request)
    return redirect("/")

def browse(request):
    # Fetch all apps and categories
    apps = App.objects.all().prefetch_related('data', 'category')
    categories = Category.objects.all()

    # Calculate risk score for each app
    for app in apps:
        sensitivities = [data.sensitivity for data in app.data.all()]
        if 'high' in sensitivities:
            app.risk_score = 'high'
        elif 'medium' in sensitivities:
            app.risk_score = 'medium'
        else:
            app.risk_score = 'low'

    context = {
        'apps': apps,
        'categories': categories,
    }
    return render(request, 'browse.html', context)

def works(request):
    return render(request, 'works.html')

def profile(request):
    return render(request, 'profile.html')

def contact(request):
    return render(request, 'contact.html')
