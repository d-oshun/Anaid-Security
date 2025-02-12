from django.urls import path
from . import views
from .views import web_scrape_handler
urlpatterns = [
   path('', views.index, name="index"),
       path('web_scrape_handler/', web_scrape_handler, name='web_scrape_handler'),
]