from django.db import models
from django.contrib.auth.models import User

# Create your models here.

Categories = [
    ("MEAL","Meal"),
    ("PIZZA","Pizza"),
    ("BURGER","Burger"),
    ("BREVERAGES","Breverages"),
    ("DESSARTS","Dessarts") 
]

# Size_chart = [
#     ("REGULAR","regular"),
#     ("MEDIUM","medium"),
#     ("LARGE","large")
# ]


class FoodItems(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    rating = models.IntegerField()
    food_img = models.ImageField(upload_to="foodimg/",blank=True, null=True)
    description = models.TextField()
    Category = models.CharField(max_length=10,choices=Categories)
    
    def __str__(self):
        return self.name

class SizeChart(models.Model):
    size_type = models.CharField(max_length=50)   
    size_in_cm = models.CharField(max_length=50)  
    price = models.IntegerField(default=0)
    
    def __str__(self):
        return f"{self.size_type} ({self.size_in_cm})"

class Basetype(models.Model):
    basename = models.CharField(max_length=100)
    base_img = models.ImageField(upload_to='baseimg/', blank=True, null=True)
    
    def __str__(self):
        return self.basename

class Toppings(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.IntegerField(default=1)
    price = models.IntegerField(default=0)
    topping_img = models.ImageField(upload_to='toppings/', blank=True, null=True)

    def __str__(self):
        return self.name

class Sauces(models.Model):
    sname = models.CharField(max_length=100)
    simg = models.ImageField(upload_to='sauceimg/', blank=True, null=True)
    price = models.IntegerField(default=0)

    def __str__(self):
        return self.sname

class customize_options(models.Model):
    food_type = models.CharField(max_length=100, choices=Categories)
    size = models.ForeignKey(SizeChart, related_name="sizechart", on_delete=models.CASCADE)
    base = models.ForeignKey(Basetype, related_name="basetype", on_delete=models.CASCADE, null=True, blank=True)
    toppings = models.ForeignKey(Toppings, related_name="toppings", on_delete=models.CASCADE, null=True, blank=True)
    sauces = models.ForeignKey(Sauces, related_name="sauces", on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f"Customization for {self.get_food_type_display()}"

class cart(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    rating = models.IntegerField()
    food_img = models.ImageField(upload_to="foodimg/",blank=True, null=True)
    quantity = models.IntegerField(default=1)

import uuid
class Order_details(models.Model):
    order_id = models.CharField(max_length=100,default=uuid.uuid4,unique=True,editable=False)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    fooddetails = models.TextField()
    qty = models.IntegerField()
    total_price = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.order_id}"


