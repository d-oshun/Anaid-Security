from django.urls import path
from . import views
from .views import *

urlpatterns = [
   path('', views.index, name="index"),
   path('update_apps/', views.update_apps, name="update_apps"),
   path('login/', UserLoginView.as_view(), name="login"),  
   path('logout/', views.logout_user, name='logout'),
   path('browse/', views.browse, name='browse'),
   path('browse/<int:app_id>', views.app, name='app'),
   path('add_app/<int:app_id>/', add_app, name='add_app'),
   path('profile/', views.profile, name='profile'),
   path('works/', views.works, name='works'),
   path('contact/', views.contact, name='contact'),
   path('extension_handler/', extension_handler, name='extension_handler'),
   path('signup/', UserSignupView.as_view(), name='signup'),
   path('get-csrf-token/', get_csrf_token, name='get_csrf_token'),
]

