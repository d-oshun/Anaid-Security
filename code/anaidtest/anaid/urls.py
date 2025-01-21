from django.urls import path
from . import views

urlpatterns = [
   path('', views.index, name="index"),
   path('update_apps/', views.update_apps, name="update_apps"),
]