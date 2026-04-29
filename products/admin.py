from django.contrib import admin

from .models import Product


class ProductAdmin(admin.ModelAdmin):
    
    search_fields =('name',)
    list_filter =('created_at',)
    ordering =('created_at',)
    list_per_page =5
    
admin.site.register(Product,ProductAdmin)


