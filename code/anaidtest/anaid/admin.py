# from django.contrib import admin
# from .models import * 
# from django.contrib.auth.admin import UserAdmin



# class DataAdmin(admin.ModelAdmin):
#     list_display = ('id', 'name', 'sensitivity')
#     list_filter = ('sensitivity',)
#     search_fields = ('name',)

# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ('id', 'name')
#     search_fields = ('name',)

# class APPAdmin(admin.ModelAdmin):
#     list_display = ('id', 'APP_id', 'name', 'category')
#     list_filter = ('category',)
#     search_fields = ('name',)

# class CustomUserAdmin(UserAdmin):
#     list_display = ('email', 'first_name', 'last_name', 'is_staff', 'is_superuser')
#     search_fields = ('email', 'first_name', 'last_name')
#     list_filter = ('is_staff', 'is_superuser')
#     ordering = ('email',)



# admin.site.register(Category, CategoryAdmin)
# admin.site.register(APP, APPAdmin)
# admin.site.register(Data, DataAdmin)
# admin.site.register(User, CustomUserAdmin)


from django.contrib import admin
from .models import * 



class DataAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'sensitivity')
    list_filter = ('sensitivity',)
    search_fields = ('name',)

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

class APPAdmin(admin.ModelAdmin):
    list_display = ('id', 'APP_id', 'name', 'category')
    list_filter = ('category',)
    search_fields = ('name',)
admin.site.register(Category, CategoryAdmin)
admin.site.register(APP, APPAdmin)
admin.site.register(Data, DataAdmin)
