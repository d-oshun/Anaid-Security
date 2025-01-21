from django.contrib import admin
from .models import * 

admin.site.register(App)
class AppAdmin(admin.ModelAdmin):
    list_display = ['id', 'app_name', 'app_id']
    filter_horizontal = ['data']

admin.site.register(Data)
class DataAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']