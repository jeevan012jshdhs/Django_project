from django import forms
from django.db import models
from foods.models import FoodItems 

class AddFoodForm(forms.ModelForm):
    class Meta:
        model = FoodItems
        fields = "__all__"

class userForm(forms.Form):
    email = forms.EmailField(label="Enter Email to Receive Invoice", widget=forms.EmailInput(attrs={'class': 'form-control'}))