from django.db import models

class FoodItem(models.Model):
    # Categories like 'Breakfast', 'Lunch', etc.
    CATEGORY_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snacks', 'Snacks'),
    ]
    
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    is_drink = models.BooleanField(default=False) # True if it's a drink, False if food
    calories = models.IntegerField(default=0)
    health_status = models.CharField(max_length=20, default="Healthy") # Healthy, Moderate, Avoid

    def __str__(self):
        return self.name