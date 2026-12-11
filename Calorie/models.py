from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Profile(models.Model):
    GENDER_CHOICES = [
        ('male','Male'),
        ('female','Female')
    ]
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10,choices=GENDER_CHOICES)
    height = models.FloatField()
    weight = models.FloatField()

    def __str__(self):
        return self.name


class FoodEntry(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    item_name = models.CharField(max_length=200)
    calorie = models.FloatField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.item_name