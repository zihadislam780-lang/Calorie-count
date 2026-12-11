from django import forms
from .models import *

class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ['name','age','gender','height','weight']


class FoodEntryForm(forms.ModelForm):

    class Meta:
        model = FoodEntry
        fields = ['item_name','calorie']