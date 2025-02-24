from django.shortcuts import render
import requests
from django.http import JsonResponse, HttpResponse
from bs4 import BeautifulSoup
import json
from .models import *
from .forms import * 
from django.views.generic import CreateView
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.urls import path, include
from django.contrib import messages
from django.http import HttpResponse
from anaid.utils import *
from anaid.models import *
from django.shortcuts import redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.middleware.csrf import get_token
from rest_framework_simplejwt.tokens import RefreshToken


class UserLoginView(LoginView):
    template_name = 'login.html'

    def get_success_url(self):
        return '/'

    def form_valid(self, form):
        # Check if the request is from an API (e.g., Chrome extension)
        if self.request.headers.get("Content-Type") == "application/json":

            # Extract the email and password from the request data
            data = json.loads(self.request.body)
            email = data.get("email")
            password = data.get("password")
            # Authenticate the user
            user = authenticate(self.request, email=email, password=password)

            #user = form.get_user()

            if user is not None:
                # Return a success response with a token

                token = RefreshToken.for_user(user)
                # Return the token in the response
                return JsonResponse({
                    "token": str(token.access_token),  # Replace with actual token generation logic
                    "message": "Login successful"
                })
            else:
                # Return an error response for invalid credentials
                return JsonResponse({"error": "Invalid email or password"}, status=400)
        return super().form_valid(form)


    def form_invalid(self, form):
        # Check if the request is from an API (e.g., Chrome extension)
        if self.request.headers.get("Content-Type") == "application/json":
            # Return an error response for invalid form data
            return JsonResponse({"error": "Invalid form data"}, status=400)
        else:
            # Handle regular HTML form submission
            return super().form_invalid(form)

def get_csrf_token(request):
    token = get_token(request)
    response = JsonResponse({"csrftoken": token})
    response.set_cookie("csrftoken", token, domain="localhost", secure=True, httponly=False)
    return response

def index(request):
    scraped_data = None
    category = None
    app_name = None
    app_id = None

    if request.method == 'POST':
        url = request.POST.get('url')
        if url:
            extracted_app_id = get_appid(url)  # This extracts the APP_id from the URL
            print(f"Extracted App ID: {extracted_app_id}")

            existing_app = APP.objects.filter(APP_id=extracted_app_id).first()
            if existing_app:
                app_id = existing_app.id  # Use the primary key (id)
                app_name = existing_app.name
                category = existing_app.category
                scraped_data = existing_app.data.all()
            else:
                category = get_cat(url)
                app_name = get_app_name(url)
                scraped_data = scrape_data(url)
                webapp_scrape_handler(extracted_app_id, app_name, category, scraped_data)
                print(scraped_data)

                # Query again for the newly created app
                new_app = APP.objects.filter(APP_id=extracted_app_id).first()
                if new_app:
                    app_id = new_app.id
                    app_name = new_app.name
                    category = new_app.category

    return render(request, 'index.html', {
        "scraped_data": scraped_data, 
        "category": category, 
        "app_id": app_id, 
        "app_name": app_name
    })


def update_apps(request):
    if request.method == 'POST':
        url = request.POST.get("url")
        scraped_data = scrape_data(url)
        for item in scraped_data:
            obj, created = App.objects.get_or_create(app_id=item)
            if created:
                obj.save()
    return JsonResponse({'status': 'success'})


# class UserLoginView(LoginView):
#     template_name='login.html'

#     def get_success_url(self):
#         return '/'


class UserSignupView(CreateView):
    model = User
    form_class = UserSignupForm
    template_name = 'signup.html'

    def form_valid(self, form):
        user = form.save(commit=False)  # Create user but don't save yet
        user.set_password(form.cleaned_data["password1"])  # Securely hash password
        user.save()  # Now save user
        login(self.request, user)  # Log in the user automatically
        messages.success(self.request, f"Successfully registered as {user.first_name}")
        return redirect("/")  # Redirect to home after successful signup

    def form_invalid(self, form):
        messages.error(self.request, "There was an error with your signup.")
        return self.render_to_response(self.get_context_data(form=form))  # Re-render form with errors


def logout_user(request):
    logout(request)
    return redirect("/")

def browse(request):
    # Fetch all apps and categories
    apps = APP.objects.all().prefetch_related('data', 'category')  # Corrected model name
    categories = Category.objects.all()

    context = {
        'apps': apps,
        'categories': categories,
    }
    return render(request, 'browse.html', context)



def works(request):
    return render(request, 'works.html')

@login_required(login_url='/login/')
def profile(request):
    user = request.user
    user_apps = request.user.apps.all()  # Fetch user's apps
    categories = Category.objects.all() 
    return render(request, 'profile.html', {'user_apps': user_apps, 'categories' : categories})


def contact(request):
    return render(request, 'contact.html')

@csrf_exempt  
def extension_handler(request):
    if request.method == "POST":
        try:
            
            data = json.loads(request.body)
            app_id = data.get("appId")
            app_name = data.get("appName")
            app_category = data.get("appCategory")
            app_data = data.get("appData")

            unique_app_data = []
            for item in app_data:
                if item not in unique_app_data:
                    unique_app_data.append(item)
            app_data = unique_app_data

            print(f"Received data: {app_id}, {app_name}, {app_category}, {app_data}")

            
            if app_category:
                category_obj, cat_created = Category.objects.get_or_create(name=app_category)
                if category_obj:
                    the_cat = category_obj
                    print(f"Category object: {the_cat}")
                else:
                    the_cat = cat_created

                app, created = APP.objects.get_or_create(APP_id=app_id, defaults={'name': app_name, 'category': the_cat})
                if created:
                    for data_item in app_data:
                        data_obj, dat_created = Data.objects.get_or_create(name=data_item)
                        created.data.add(data_obj)
                        created.save()

                    risk_score = calculate_risk_scores(created)
                    rel_risk_score = calculate_rel_risk(app_name)
                    calculate_category_risk(the_cat)

                    response_data = {
                        "app_id": app_id,
                        "app_name": app_name,
                        "app_category": app_category,
                        "app_data": app_data,
                        "risk_score": risk_score,
                        "rel_risk_score": rel_risk_score
                    }
                elif app:
                    for data_item in app_data:
                        data_obj, dat_created = Data.objects.get_or_create(name=data_item)
                        app.data.add(data_obj)
                        app.save()

                    rel_risk = calculate_rel_risk(app_name)
                    risk_score = calculate_risk_scores(app)
                
                    response_data = {
                        "app_id": app_id,
                        "app_name": app_name,
                        "app_category": app_category,
                        "app_data": app_data,
                        "risk_score": risk_score,
                        "rel_risk_score": rel_risk,
                    }   

            print("sending response")
            return JsonResponse(response_data, status=200)
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=500)
    return JsonResponse({"status": "error", "message": "Invalid request method"}, status=400)

def app(request, app_id):
    app = get_object_or_404(APP, id=app_id)
    data_counts = {
        'high': app.data.filter(sensitivity='high').count(),
        'medium': app.data.filter(sensitivity='medium').count(),
        'low': app.data.filter(sensitivity='low').count(),
        'uncategorized': app.data.filter(sensitivity__isnull=True).count(),
    }
    return render(request, 'app.html', {'app': app,  'data_counts': data_counts})


@login_required
def add_app(request, app_id):
    app = get_object_or_404(APP, id=app_id)

    if request.user.apps.filter(id=app.id).exists():
        return JsonResponse({"status": "error", "message": "App already added to profile"}, status=400)

    request.user.apps.add(app)
    return JsonResponse({"status": "success", "message": "App added to profile"})