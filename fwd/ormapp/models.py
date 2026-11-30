
from django.db import models

class FoodItem(models.Model):
    food_id = models.AutoField(primary_key=True)
    food_name = models.CharField(max_length=100)
    restaurant_name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.IntegerField()
    rating = models.FloatField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.food_name
