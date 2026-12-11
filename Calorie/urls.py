from django.urls import path
from .views import *

urlpatterns = [
    path('register/',register,name='register'),
    path('login/',user_login,name='login'),
    path('logout/',user_logout,name='logout'),
    path('profile/',profile,name='profile'),
    path('add_food/', add_food, name='add_food'),
    path('dashboard/', dashboard, name='dashboard'),
]