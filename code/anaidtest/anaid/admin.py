from django.contrib import admin
from .models import * 



class DataAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'sensitivity')
    list_filter = ('sensitivity',)
    search_fields = ('name',)

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

class AppAdmin(admin.ModelAdmin):
    list_display = ('id', 'app_id', 'name', 'category')
    list_filter = ('category',)
    search_fields = ('name',)
admin.site.register(Category, CategoryAdmin)
admin.site.register(App, AppAdmin)
admin.site.register(Data, DataAdmin)