from django.urls import path
from . import views
from .views import *

urlpatterns = [
   path('', views.index, name="index"),
   path('update_apps/', views.update_apps, name="update_apps"),
   path('login/', UserLoginView.as_view(), name="login"),  
   path('logout/', views.logout_user, name='logout'),
   path('browse/', views.browse, name='browse'),
   path('profile/', views.profile, name='profile'),
   path('works/', views.works, name='works'),
   path('contact/', views.contact, name='contact'),
   path('web_scrape_handler/', web_scrape_handler, name='web_scrape_handler'),
   path('signup/', UserSignupView.as_view(), name='signup'),
]

