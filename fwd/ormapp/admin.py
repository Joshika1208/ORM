
from django.contrib import admin
from .models import FoodItem

class FoodItemAdmin(admin.ModelAdmin):
    list_display = (
        'food_id',
        'food_name',
        'restaurant_name',
        'category',
        'price',
        'rating',
        'is_available'
    )

admin.site.register(FoodItem, FoodItemAdmin)
