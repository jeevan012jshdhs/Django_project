from django.contrib import admin
from foods.models import FoodItems, SizeChart, Basetype, Toppings, Sauces, customize_options, Order_details

# Register your models here.
admin.site.register(FoodItems)
admin.site.register(SizeChart)
admin.site.register(Basetype)
admin.site.register(Toppings)
admin.site.register(Sauces)
admin.site.register(customize_options)
admin.site.register(Order_details)


